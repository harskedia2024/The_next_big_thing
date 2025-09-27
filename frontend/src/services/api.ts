// API service for communicating with Django backend
const API_BASE_URL = 'http://127.0.0.1:8000/api';

export interface Country {
  id: number;
  name: string;
  code: string;
}

export interface DIYItem {
  id: number;
  name: string;
  description: string;
  category: string;
  difficulty_level: string;
  estimated_time: string;
  materials_needed: string[];
  instructions: string;
  image_url?: string;
}

export interface EventLead {
  id?: number;
  name: string;
  email: string;
  phone?: string;
  event_type: string;
  event_date?: string;
  guest_count?: number;
  budget_range?: string;
  location?: string;
  special_requests?: string;
  created_at?: string;
}

export interface Brief {
  id?: number;
  event_type: string;
  event_date: string;
  guest_count: number;
  budget_range: string;
  location: string;
  theme: string;
  special_requests: string;
  contact_name: string;
  contact_email: string;
  contact_phone: string;
  created_at?: string;
}

// Generic API call function
async function apiCall<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  const url = `${API_BASE_URL}${endpoint}`;
  
  const defaultOptions: RequestInit = {
    headers: {
      'Content-Type': 'application/json',
    },
    ...options,
  };

  try {
    const response = await fetch(url, defaultOptions);
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    return await response.json();
  } catch (error) {
    console.error('API call failed:', error);
    throw error;
  }
}

// Health check
export const checkHealth = async (): Promise<{ status: string }> => {
  return apiCall<{ status: string }>('/health/');
};

// Countries API
export const getCountries = async (): Promise<Country[]> => {
  const response = await apiCall<{ results: Country[] }>('/countries/');
  return response.results || [];
};

// DIY Items API
export const getDIYItems = async (): Promise<DIYItem[]> => {
  const response = await apiCall<{ results: DIYItem[] }>('/diy-items/');
  return response.results || [];
};

// Event Leads API
export const createEventLead = async (leadData: Omit<EventLead, 'id' | 'created_at'>): Promise<EventLead> => {
  return apiCall<EventLead>('/event-leads/', {
    method: 'POST',
    body: JSON.stringify(leadData),
  });
};

export const getEventLeads = async (): Promise<EventLead[]> => {
  const response = await apiCall<{ results: EventLead[] }>('/event-leads/');
  return response.results || [];
};

// Briefs API
export const createBrief = async (briefData: Omit<Brief, 'id' | 'created_at'>): Promise<Brief> => {
  return apiCall<Brief>('/briefs/', {
    method: 'POST',
    body: JSON.stringify(briefData),
  });
};

export const getBriefs = async (): Promise<Brief[]> => {
  const response = await apiCall<{ results: Brief[] }>('/briefs/');
  return response.results || [];
};

// Contact form submission (using Django template endpoint)
export const submitContactForm = async (formData: {
  name: string;
  email: string;
  subject: string;
  message: string;
}): Promise<Response> => {
  // First get CSRF token
  const csrfResponse = await fetch('http://127.0.0.1:8000/contact/', {
    method: 'GET',
    credentials: 'include',
  });
  
  const csrfText = await csrfResponse.text();
  const csrfMatch = csrfText.match(/name='csrfmiddlewaretoken' value='([^']+)'/);
  const csrfToken = csrfMatch ? csrfMatch[1] : '';

  const form = new FormData();
  form.append('name', formData.name);
  form.append('email', formData.email);
  form.append('subject', formData.subject);
  form.append('message', formData.message);
  form.append('csrfmiddlewaretoken', csrfToken);

  return fetch('http://127.0.0.1:8000/contact/', {
    method: 'POST',
    body: form,
    credentials: 'include',
    headers: {
      'X-CSRFToken': csrfToken,
    },
  });
};
