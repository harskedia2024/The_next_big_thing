from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny
from django.shortcuts import render, redirect
from django.urls import reverse
from django.core.mail import mail_admins, send_mail
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
from .models import Brief, EventLead
from .serializers import BriefSerializer, EventLeadSerializer
from .forms import BriefForm, EventLeadForm


class BriefViewSet(viewsets.ModelViewSet):
    queryset = Brief.objects.all().order_by('-created_at')
    serializer_class = BriefSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        if user.is_authenticated and user.is_staff:
            return qs
        if user.is_authenticated:
            return qs.filter(user=user)
        return qs.none()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user if self.request.user.is_authenticated else None)


class EventLeadViewSet(viewsets.ModelViewSet):
    queryset = EventLead.objects.all().order_by('-created_at')
    serializer_class = EventLeadSerializer
    permission_classes = [AllowAny]


# Simple Django-template based wizard and lead forms
def start_plan(request):
    if request.method == 'POST':
        form = BriefForm(request.POST)
        if form.is_valid():
            brief = form.save(commit=False)
            brief.user = request.user if request.user.is_authenticated else None
            brief.save()
            # Send HTML email to admins
            admin_html = render_to_string('emails/admin_brief_notification.html', {'brief': brief})
            admin_msg = EmailMultiAlternatives(
                subject=f"New Brief: {brief.event_type}",
                body=f"Brief #{brief.id} from {brief.user or 'guest'}\nPreference: {brief.preference}",
                from_email=None,
                to=['admin@example.com']
            )
            admin_msg.attach_alternative(admin_html, "text/html")
            admin_msg.send()

            # Send HTML email to user
            if brief.user and brief.user.email:
                user_html = render_to_string('emails/brief_received.html', {'brief': brief})
                user_msg = EmailMultiAlternatives(
                    subject="We received your plan request - CelebratePro",
                    body="Thanks! Our team will reach out soon.",
                    from_email=None,
                    to=[brief.user.email]
                )
                user_msg.attach_alternative(user_html, "text/html")
                user_msg.send()
            return redirect(reverse('plan_thanks'))
    else:
        form = BriefForm()
    return render(request, 'planning/start_plan.html', {'form': form})


def plan_thanks(request):
    return render(request, 'planning/plan_thanks.html')


def event_lead(request):
    if request.method == 'POST':
        form = EventLeadForm(request.POST)
        if form.is_valid():
            lead = form.save()
            mail_admins(
                subject=f"New Event Lead: {lead.lead_type}",
                message=f"Lead #{lead.id} {lead.full_name} <{lead.email}> {lead.phone}",
            )
            # No user email necessarily; skip send_mail here
            return redirect(reverse('lead_thanks'))
    else:
        form = EventLeadForm()
    return render(request, 'planning/event_lead.html', {'form': form})


def lead_thanks(request):
    return render(request, 'planning/lead_thanks.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()
        mail_admins(
            subject=f"Contact from {name}",
            message=f"From: {name} <{email}>\n\n{message}",
        )
        return redirect(reverse('contact_thanks'))
    return render(request, 'contact.html')


def contact_thanks(_request):
    return render(_request, 'contact_thanks.html')


# Bumble-style wizard (one question at a time)
WIZARD_QUESTIONS = [
    {"key": "event_type", "label": "What are we celebrating? (e.g., Birthday, Anniversary)", "type": "text"},
    {"key": "event_date", "label": "When is the date?", "type": "date"},
    {"key": "relationship", "label": "Your relationship to the honoree?", "type": "text"},
    {"key": "honoree_name", "label": "What is their name?", "type": "text"},
    {"key": "likes", "label": "What do they like? (music, food, hobbies)", "type": "textarea"},
    {"key": "dislikes", "label": "Anything to avoid?", "type": "textarea"},
    {"key": "budget_max", "label": "What is your rough budget (₹)?", "type": "number"},
    {"key": "preference", "label": "Do you want Plan Only or Plan + Arrange?", "type": "select", "choices": [("PLAN_ONLY", "Plan Only"), ("PLAN_AND_ARRANGE", "Plan + Arrange")]},
]


def wizard_step(request, idx: int):
    total = len(WIZARD_QUESTIONS)
    if idx < 0 or idx >= total:
        return redirect(reverse('wizard_step', args=[0]))

    answers = request.session.get('wizard_answers', {})
    q = WIZARD_QUESTIONS[idx]

    if request.method == 'POST':
        value = request.POST.get('value', '').strip()
        answers[q['key']] = value
        request.session['wizard_answers'] = answers
        if idx + 1 < total:
            return redirect(reverse('wizard_step', args=[idx + 1]))
        return redirect(reverse('wizard_summary'))

    progress_percent = int((idx / total) * 100)
    
    return render(request, 'planning/wizard_step.html', {
        'idx': idx,
        'total': total,
        'q': q,
        'value': answers.get(q['key'], ''),
        'progress_percent': progress_percent,
    })


def wizard_summary(request):
    answers = request.session.get('wizard_answers', {})
    if request.method == 'POST':
        # create Brief from answers (minimal fields; others remain blank)
        brief = Brief.objects.create(
            user=request.user if request.user.is_authenticated else None,
            event_type=answers.get('event_type', ''),
            honoree_name=answers.get('honoree_name', ''),
            relationship=answers.get('relationship', ''),
            event_date=answers.get('event_date') or None,
            likes=answers.get('likes', ''),
            dislikes=answers.get('dislikes', ''),
            budget_max=int(answers.get('budget_max') or 0) or None,
            preference=answers.get('preference') or 'PLAN_ONLY',
            answers=answers,
        )
        # Send HTML email to admins
        admin_html = render_to_string('emails/admin_brief_notification.html', {'brief': brief})
        admin_msg = EmailMultiAlternatives(
            subject=f"New Brief (wizard): {brief.event_type}",
            body=f"Brief #{brief.id} from {brief.user or 'guest'}\nPreference: {brief.preference}",
            from_email=None,
            to=['admin@example.com']
        )
        admin_msg.attach_alternative(admin_html, "text/html")
        admin_msg.send()

        # Send HTML email to user
        if brief.user and brief.user.email:
            user_html = render_to_string('emails/brief_received.html', {'brief': brief})
            user_msg = EmailMultiAlternatives(
                subject="We received your plan request - CelebratePro",
                body="Thanks! Our team will reach out soon.",
                from_email=None,
                to=[brief.user.email]
            )
            user_msg.attach_alternative(user_html, "text/html")
            user_msg.send()
        # cleanup session
        if 'wizard_answers' in request.session:
            del request.session['wizard_answers']
        return redirect('plan_thanks')

    # allow editing by jumping back to steps
    items = []
    for i, q in enumerate(WIZARD_QUESTIONS):
        items.append({
            'idx': i,
            'label': q['label'],
            'value': answers.get(q['key'], ''),
        })
    return render(request, 'planning/wizard_summary.html', {'items': items})

# Create your views here.
