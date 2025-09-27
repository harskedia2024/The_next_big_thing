import React, { useState, useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom'
import axios from 'axios'
import Login from './components/Login'
import Signup from './components/Signup'

// API base URL
const API_BASE = 'http://localhost:8000/api'

// Types
interface Country {
  id: number
  name: string
}

interface DIYItem {
  id: number
  name: string
  description: string
  price: number
  category: string
  image?: string
}

interface Brief {
  id: number
  event_type: string
  preference: string
  created_at: string
  status: string
}

// Enhanced Dark Theme Header Component
const Header = ({ user, onLogout }) => {
  const [scrolled, setScrolled] = useState(false)

  useEffect(() => {
    const handleScroll = () => {
      setScrolled(window.scrollY > 50)
    }
    window.addEventListener('scroll', handleScroll)
    return () => window.removeEventListener('scroll', handleScroll)
  }, [])

  return (
    <header className={`fixed top-0 w-full z-50 transition-all duration-500 ${
      scrolled ? 'bg-gray-900/95 backdrop-blur-xl shadow-2xl' : 'bg-transparent'
    }`}>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center py-4">
          <Link to="/" className="flex items-center space-x-3 group">
            <div className="w-12 h-12 bg-gradient-to-br from-cyan-500 via-blue-500 to-purple-600 rounded-xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300 shadow-lg">
              <span className="text-white font-bold text-xl">CP</span>
            </div>
            <span className="text-3xl font-black text-white group-hover:text-cyan-400 transition-colors duration-300">CelebratePro</span>
          </Link>
          
          <nav className="hidden md:flex space-x-8">
            <Link to="/" className="text-gray-300 hover:text-cyan-400 transition-colors font-semibold text-lg hover:scale-105 transform duration-300">Home</Link>
            <Link to="/wizard" className="text-gray-300 hover:text-cyan-400 transition-colors font-semibold text-lg hover:scale-105 transform duration-300">Start Plan</Link>
            <Link to="/catalog" className="text-gray-300 hover:text-cyan-400 transition-colors font-semibold text-lg hover:scale-105 transform duration-300">DIY Gifts</Link>
            <Link to="/pricing" className="text-gray-300 hover:text-cyan-400 transition-colors font-semibold text-lg hover:scale-105 transform duration-300">Pricing</Link>
            <Link to="/contact" className="text-gray-300 hover:text-cyan-400 transition-colors font-semibold text-lg hover:scale-105 transform duration-300">Contact</Link>
          </nav>

          <div className="flex items-center space-x-6">
            {user ? (
              <div className="flex items-center space-x-4">
                <span className="text-gray-300 text-sm">Welcome, {user.first_name || user.email_id}</span>
                <button 
                  onClick={onLogout}
                  className="bg-gray-700 hover:bg-gray-600 text-white px-4 py-2 rounded-xl font-semibold transition-colors"
                >
                  Logout
                </button>
              </div>
            ) : (
              <div className="flex items-center space-x-3">
                <Link 
                  to="/login" 
                  className="text-gray-300 hover:text-cyan-400 font-semibold transition-colors"
                >
                  Login
                </Link>
                <Link 
                  to="/signup" 
                  className="bg-gradient-to-r from-cyan-500 to-purple-500 text-white px-6 py-3 rounded-xl font-bold hover:from-cyan-400 hover:to-purple-400 transition-all transform hover:scale-105"
                >
                  Sign Up
                </Link>
              </div>
            )}
          </div>
        </div>
      </div>
    </header>
  )
}

// Stunning Dark Theme Hero Section
const HeroSection = () => {
  return (
    <div className="relative min-h-screen flex items-center justify-center overflow-hidden">
      {/* Animated Dark Background */}
      <div className="absolute inset-0 bg-gradient-to-br from-gray-900 via-gray-800 to-black"></div>
      <div className="absolute inset-0 bg-gradient-to-r from-cyan-900/20 via-blue-900/20 to-purple-900/20 animate-pulse"></div>
      
      {/* Floating Particles Effect */}
      <div className="absolute inset-0 overflow-hidden">
        {[...Array(50)].map((_, i) => (
          <div
            key={i}
            className="absolute w-1 h-1 bg-cyan-400 rounded-full animate-pulse"
            style={{
              left: `${Math.random() * 100}%`,
              top: `${Math.random() * 100}%`,
              animationDelay: `${Math.random() * 3}s`,
              animationDuration: `${2 + Math.random() * 3}s`
            }}
          />
        ))}
      </div>
      
      {/* Gradient Overlays */}
      <div className="absolute inset-0 bg-gradient-to-r from-black/60 via-transparent to-black/60 z-10"></div>
      <div className="absolute inset-0 bg-gradient-to-b from-transparent via-black/40 to-black/80 z-10"></div>
      
      <div className="relative z-20 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h1 className="text-7xl md:text-9xl font-black text-white mb-8 leading-tight">
          Make Every
          <span className="block bg-gradient-to-r from-cyan-400 via-blue-500 to-purple-600 bg-clip-text text-transparent animate-pulse">
            Celebration
          </span>
          Unforgettable
        </h1>
        
        <p className="text-2xl md:text-3xl text-gray-300 mb-12 max-w-5xl mx-auto leading-relaxed font-light">
          We help busy people create magical moments for their loved ones. 
          From intimate birthdays to grand celebrations, we make effort look effortless.
        </p>
        
        <div className="flex flex-col sm:flex-row gap-8 justify-center items-center">
          <Link 
            to="/wizard" 
            className="group relative bg-gradient-to-r from-cyan-600 via-blue-600 to-purple-600 text-white px-16 py-6 rounded-2xl text-2xl font-bold hover:from-cyan-500 hover:via-blue-500 hover:to-purple-500 transition-all duration-500 transform hover:scale-110 shadow-2xl hover:shadow-cyan-500/25"
          >
            <span className="relative z-10">Start Planning</span>
            <div className="absolute inset-0 bg-gradient-to-r from-cyan-500 via-blue-500 to-purple-500 rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
          </Link>
          
          <Link 
            to="/catalog" 
            className="group flex items-center space-x-4 bg-gray-800/50 text-white px-12 py-6 rounded-2xl text-2xl font-semibold hover:bg-gray-700/50 transition-all duration-500 border border-gray-600/50 hover:border-cyan-400/50 hover:scale-105"
          >
            <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M14.828 14.828a4 4 0 01-5.656 0M9 10h1m4 0h1m-6 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            <span>Browse DIY Gifts</span>
          </Link>
        </div>
        
        <div className="mt-16 text-gray-400 text-xl">
          <p className="flex items-center justify-center space-x-4">
            <span className="text-cyan-400">✨</span>
            <span>First plan FREE</span>
            <span className="text-gray-600">•</span>
            <span className="text-blue-400">🎯</span>
            <span>Personalized</span>
            <span className="text-gray-600">•</span>
            <span className="text-purple-400">🚀</span>
            <span>Full Service</span>
          </p>
        </div>
      </div>
    </div>
  )
}

// Enhanced Dark Theme Content Rows
const ContentRow = ({ title, children, className = "" }: { title: string, children: React.ReactNode, className?: string }) => {
  return (
    <div className={`mb-20 ${className}`}>
      <h2 className="text-4xl font-bold text-white mb-8 px-4 sm:px-6 lg:px-8 bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">{title}</h2>
      <div className="flex space-x-6 overflow-x-auto pb-6 px-4 sm:px-6 lg:px-8 scrollbar-hide">
        {children}
      </div>
    </div>
  )
}

// Enhanced Dark Theme Card Component
const ContentCard = ({ children, className = "" }: { children: React.ReactNode, className?: string }) => {
  return (
    <div className={`flex-shrink-0 w-80 bg-gray-800/30 backdrop-blur-xl rounded-2xl border border-gray-700/50 hover:bg-gray-700/40 transition-all duration-500 hover:scale-105 hover:shadow-2xl hover:shadow-cyan-500/10 group ${className}`}>
      {children}
    </div>
  )
}

// Main Home Component with Enhanced Dark Theme
const Home = ({ user, onLogout }) => {
  const [countries, setCountries] = useState<Country[]>([])
  const [diyItems, setDiyItems] = useState<DIYItem[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [countriesRes, diyRes] = await Promise.all([
          axios.get(`${API_BASE}/countries/`),
          axios.get(`${API_BASE}/diy-items/`)
        ])
        setCountries(countriesRes.data)
        setDiyItems(diyRes.data)
      } catch (error) {
        console.error('Error fetching data:', error)
      } finally {
        setLoading(false)
      }
    }
    fetchData()
  }, [])

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-900 flex items-center justify-center">
        <div className="text-center">
          <div className="w-16 h-16 border-4 border-cyan-400 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <div className="text-white text-2xl font-bold">Loading...</div>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-900 text-white">
      <Header user={user} onLogout={onLogout} />
      <HeroSection />
      
      <main className="relative z-10 bg-gray-900">
        {/* Featured DIY Items */}
        <ContentRow title="🎁 Featured DIY Gifts">
          {diyItems.slice(0, 5).map(item => (
            <ContentCard key={item.id}>
              <div className="p-6">
                <div className="w-full h-56 bg-gradient-to-br from-cyan-500 via-blue-500 to-purple-600 rounded-xl mb-6 flex items-center justify-center group-hover:scale-105 transition-transform duration-300">
                  <span className="text-6xl">🎁</span>
                </div>
                <h3 className="text-2xl font-bold text-white mb-3 group-hover:text-cyan-400 transition-colors">{item.name}</h3>
                <p className="text-gray-400 text-base mb-4 line-clamp-2">{item.description}</p>
                <div className="flex justify-between items-center mb-6">
                  <span className="text-3xl font-bold bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">₹{item.price}</span>
                  <span className="text-sm text-gray-500 bg-gray-700/50 px-3 py-1 rounded-full">{item.category}</span>
                </div>
                <button className="w-full bg-gradient-to-r from-cyan-500 to-purple-500 text-white py-3 rounded-xl font-bold hover:from-cyan-400 hover:to-purple-400 transition-all duration-300 transform hover:scale-105">
                  Express Interest
                </button>
              </div>
            </ContentCard>
          ))}
        </ContentRow>

        {/* Available Countries */}
        <ContentRow title="🌍 Available Countries">
          {countries.map(country => (
            <ContentCard key={country.id}>
              <div className="p-6 text-center">
                <div className="w-20 h-20 bg-gradient-to-br from-blue-500 to-purple-600 rounded-full flex items-center justify-center mx-auto mb-6 group-hover:scale-110 transition-transform duration-300">
                  <span className="text-3xl">🌍</span>
                </div>
                <h3 className="text-xl font-bold text-white group-hover:text-cyan-400 transition-colors">{country.name}</h3>
                <p className="text-gray-400 text-sm mt-2">Service Available</p>
              </div>
            </ContentCard>
          ))}
        </ContentRow>

        {/* Features */}
        <ContentRow title="✨ Why Choose CelebratePro">
          <ContentCard>
            <div className="p-8 text-center">
              <div className="w-20 h-20 bg-gradient-to-br from-cyan-500 to-blue-600 rounded-full flex items-center justify-center mx-auto mb-6 group-hover:scale-110 transition-transform duration-300">
                <span className="text-3xl">🎯</span>
              </div>
              <h3 className="text-2xl font-bold text-white mb-4 group-hover:text-cyan-400 transition-colors">Personalized Plans</h3>
              <p className="text-gray-400 text-base leading-relaxed">Custom celebrations tailored to your loved one's unique preferences and personality</p>
            </div>
          </ContentCard>
          
          <ContentCard>
            <div className="p-8 text-center">
              <div className="w-20 h-20 bg-gradient-to-br from-purple-500 to-pink-600 rounded-full flex items-center justify-center mx-auto mb-6 group-hover:scale-110 transition-transform duration-300">
                <span className="text-3xl">🎨</span>
              </div>
              <h3 className="text-2xl font-bold text-white mb-4 group-hover:text-purple-400 transition-colors">Creative Ideas</h3>
              <p className="text-gray-400 text-base leading-relaxed">Unique and innovative celebration concepts that show genuine effort and thoughtfulness</p>
            </div>
          </ContentCard>
          
          <ContentCard>
            <div className="p-8 text-center">
              <div className="w-20 h-20 bg-gradient-to-br from-green-500 to-teal-600 rounded-full flex items-center justify-center mx-auto mb-6 group-hover:scale-110 transition-transform duration-300">
                <span className="text-3xl">🚚</span>
              </div>
              <h3 className="text-2xl font-bold text-white mb-4 group-hover:text-green-400 transition-colors">Full Service</h3>
              <p className="text-gray-400 text-base leading-relaxed">We handle everything from initial planning to final delivery and setup</p>
            </div>
          </ContentCard>
        </ContentRow>
      </main>
    </div>
  )
}

// Enhanced Dark Theme Wizard Component
const Wizard = ({ user, onLogout }) => {
  const [currentStep, setCurrentStep] = useState(0)
  const [formData, setFormData] = useState({
    event_type: '',
    preference: '',
    budget: '',
    date: '',
    location: ''
  })

  const steps = [
    { question: "What type of celebration is this?", options: ["Birthday", "Anniversary", "Wedding", "Corporate Event", "Other"] },
    { question: "What's your budget range?", options: ["Under ₹5,000", "₹5,000 - ₹15,000", "₹15,000 - ₹50,000", "₹50,000+"] },
    { question: "When is the event?", options: ["This week", "Next week", "This month", "Next month", "Later"] },
    { question: "Where will it be held?", options: ["Home", "Restaurant", "Outdoor", "Venue", "Virtual"] },
    { question: "What style do you prefer?", options: ["Traditional", "Modern", "Rustic", "Elegant", "Fun & Casual"] }
  ]

  const handleNext = () => {
    if (currentStep < steps.length - 1) {
      setCurrentStep(currentStep + 1)
    }
  }

  const handlePrev = () => {
    if (currentStep > 0) {
      setCurrentStep(currentStep - 1)
    }
  }

  return (
    <div className="min-h-screen bg-gray-900 text-white">
      <Header user={user} onLogout={onLogout} />
      <div className="pt-20 flex items-center justify-center min-h-screen p-4">
        <div className="bg-gray-800/50 backdrop-blur-xl rounded-3xl p-10 max-w-3xl w-full border border-gray-700/50 shadow-2xl">
          <div className="text-center mb-10">
            <h2 className="text-5xl font-black text-white mb-6 bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">Plan Your Perfect Celebration</h2>
            <p className="text-gray-400 text-xl mb-8">Step {currentStep + 1} of {steps.length}</p>
            <div className="w-full bg-gray-700/50 rounded-full h-4">
              <div 
                className="bg-gradient-to-r from-cyan-500 to-purple-500 h-4 rounded-full transition-all duration-700"
                style={{ width: `${((currentStep + 1) / steps.length) * 100}%` }}
              ></div>
            </div>
          </div>

          <div className="mb-10">
            <h3 className="text-3xl font-bold text-white mb-10 text-center">
              {steps[currentStep].question}
            </h3>
            <div className="grid gap-6">
              {steps[currentStep].options.map((option, index) => (
                <button
                  key={index}
                  className="w-full p-8 text-left bg-gray-700/30 hover:bg-gray-600/40 border border-gray-600/50 rounded-2xl text-white transition-all duration-500 hover:border-cyan-400/50 hover:scale-105 text-xl font-semibold group"
                  onClick={() => {
                    const field = ['event_type', 'budget', 'date', 'location', 'preference'][currentStep]
                    setFormData({...formData, [field]: option})
                    setTimeout(handleNext, 300)
                  }}
                >
                  <span className="group-hover:text-cyan-400 transition-colors">{option}</span>
                </button>
              ))}
            </div>
          </div>

          <div className="flex justify-between">
            <button
              onClick={handlePrev}
              disabled={currentStep === 0}
              className="px-10 py-4 text-white border border-gray-600/50 rounded-2xl hover:bg-gray-700/50 disabled:opacity-50 disabled:cursor-not-allowed font-semibold text-lg transition-all duration-300"
            >
              Previous
            </button>
            <button
              onClick={handleNext}
              disabled={currentStep === steps.length - 1}
              className="px-10 py-4 bg-gradient-to-r from-cyan-500 to-purple-500 text-white rounded-2xl hover:from-cyan-400 hover:to-purple-400 disabled:opacity-50 disabled:cursor-not-allowed font-semibold text-lg transition-all duration-300 transform hover:scale-105"
            >
              Next
            </button>
          </div>

          {currentStep === steps.length - 1 && (
            <div className="mt-10 text-center">
              <Link 
                to="/" 
                className="inline-block bg-gradient-to-r from-green-500 to-teal-500 text-white px-16 py-5 rounded-2xl font-black text-xl hover:from-green-400 hover:to-teal-400 transition-all transform hover:scale-110 shadow-2xl"
              >
                Submit Plan Request
              </Link>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

// Enhanced Dark Theme Catalog Component
const Catalog = ({ user, onLogout }) => {
  const [diyItems, setDiyItems] = useState<DIYItem[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchItems = async () => {
      try {
        const response = await axios.get(`${API_BASE}/diy-items/`)
        setDiyItems(response.data)
      } catch (error) {
        console.error('Error fetching DIY items:', error)
      } finally {
        setLoading(false)
      }
    }
    fetchItems()
  }, [])

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-900 flex items-center justify-center">
        <div className="text-center">
          <div className="w-16 h-16 border-4 border-cyan-400 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <div className="text-white text-2xl font-bold">Loading...</div>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-900 text-white">
      <Header user={user} onLogout={onLogout} />
      <div className="pt-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
          <h2 className="text-6xl font-black text-white text-center mb-16 bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">DIY Gifts & Experiences</h2>
          
          <div className="grid md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-8">
            {diyItems.map(item => (
              <div key={item.id} className="group bg-gray-800/30 backdrop-blur-xl rounded-3xl overflow-hidden border border-gray-700/50 hover:bg-gray-700/40 transition-all duration-500 hover:scale-105 hover:shadow-2xl hover:shadow-cyan-500/10">
                <div className="w-full h-72 bg-gradient-to-br from-cyan-500 via-blue-500 to-purple-600 flex items-center justify-center group-hover:scale-110 transition-transform duration-500">
                  <span className="text-8xl">🎁</span>
                </div>
                <div className="p-8">
                  <h3 className="text-2xl font-bold text-white mb-3 group-hover:text-cyan-400 transition-colors">{item.name}</h3>
                  <p className="text-gray-400 mb-6 line-clamp-3 text-base leading-relaxed">{item.description}</p>
                  <div className="flex justify-between items-center mb-6">
                    <span className="text-3xl font-bold bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">₹{item.price}</span>
                    <span className="text-sm text-gray-500 bg-gray-700/50 px-4 py-2 rounded-full">{item.category}</span>
                  </div>
                  <button className="w-full bg-gradient-to-r from-cyan-500 to-purple-500 text-white py-4 rounded-2xl font-bold text-lg hover:from-cyan-400 hover:to-purple-400 transition-all transform hover:scale-105 shadow-lg">
                    Express Interest
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}

// Enhanced Dark Theme Pricing Component
const Pricing = ({ user, onLogout }) => (
  <div className="min-h-screen bg-gray-900 text-white">
    <Header />
    <div className="pt-20">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <h2 className="text-6xl font-black text-white text-center mb-20 bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">Simple, Transparent Pricing</h2>
        
        <div className="grid md:grid-cols-2 gap-16">
          <div className="group bg-gray-800/30 backdrop-blur-xl rounded-3xl p-10 border border-gray-700/50 hover:bg-gray-700/40 transition-all duration-500 hover:scale-105 hover:shadow-2xl">
            <div className="text-center mb-10">
              <h3 className="text-4xl font-bold text-white mb-6">Plan Only</h3>
              <div className="text-7xl font-black bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent mb-4">₹200 - ₹350</div>
              <p className="text-gray-400 text-xl">Perfect for DIY enthusiasts</p>
            </div>
            <ul className="space-y-6 text-gray-300 text-lg">
              <li className="flex items-center">
                <span className="text-green-400 mr-4 text-2xl">✓</span>
                Personalized celebration plan
              </li>
              <li className="flex items-center">
                <span className="text-green-400 mr-4 text-2xl">✓</span>
                Creative ideas and suggestions
              </li>
              <li className="flex items-center">
                <span className="text-green-400 mr-4 text-2xl">✓</span>
                Detailed timeline
              </li>
              <li className="flex items-center">
                <span className="text-green-400 mr-4 text-2xl">✓</span>
                Vendor recommendations
              </li>
              <li className="flex items-center">
                <span className="text-green-400 mr-4 text-2xl">✓</span>
                <span className="font-bold text-green-400">First plan FREE per account</span>
              </li>
            </ul>
            <button className="w-full mt-10 bg-gradient-to-r from-cyan-500 to-purple-500 text-white py-5 rounded-2xl font-bold text-xl hover:from-cyan-400 hover:to-purple-400 transition-all transform hover:scale-105 shadow-2xl">
              Choose Plan Only
            </button>
          </div>
          
          <div className="group bg-gradient-to-br from-cyan-500/20 to-purple-500/20 backdrop-blur-xl rounded-3xl p-10 border border-cyan-400/30 hover:border-cyan-400/50 transition-all duration-500 hover:scale-105 hover:shadow-2xl hover:shadow-cyan-500/20">
            <div className="text-center mb-10">
              <h3 className="text-4xl font-bold text-white mb-6">Plan + Arrange</h3>
              <div className="text-7xl font-black bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent mb-4">Custom</div>
              <p className="text-gray-400 text-xl">Full service experience</p>
            </div>
            <ul className="space-y-6 text-gray-300 text-lg">
              <li className="flex items-center">
                <span className="text-green-400 mr-4 text-2xl">✓</span>
                Everything in Plan Only
              </li>
              <li className="flex items-center">
                <span className="text-green-400 mr-4 text-2xl">✓</span>
                Full event coordination
              </li>
              <li className="flex items-center">
                <span className="text-green-400 mr-4 text-2xl">✓</span>
                Vendor management
              </li>
              <li className="flex items-center">
                <span className="text-green-400 mr-4 text-2xl">✓</span>
                Setup and execution
              </li>
              <li className="flex items-center">
                <span className="text-green-400 mr-4 text-2xl">✓</span>
                <span className="font-bold text-cyan-400">Custom pricing based on scope</span>
              </li>
            </ul>
            <button className="w-full mt-10 bg-gradient-to-r from-cyan-500 to-purple-500 text-white py-5 rounded-2xl font-bold text-xl hover:from-cyan-400 hover:to-purple-400 transition-all transform hover:scale-105 shadow-2xl">
              Get Custom Quote
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
)

// Enhanced Dark Theme Contact Component
const Contact = ({ user, onLogout }) => (
  <div className="min-h-screen bg-gray-900 text-white">
    <Header />
    <div className="pt-20">
      <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <h2 className="text-6xl font-black text-white text-center mb-20 bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">Get In Touch</h2>
        
        <div className="bg-gray-800/30 backdrop-blur-xl rounded-3xl p-10 border border-gray-700/50 shadow-2xl">
          <form className="space-y-10">
            <div className="grid md:grid-cols-2 gap-8">
              <div>
                <label className="block text-white font-bold mb-4 text-xl">Name</label>
                <input 
                  type="text" 
                  className="w-full p-5 bg-gray-700/50 border border-gray-600/50 rounded-2xl text-white placeholder-gray-400 focus:border-cyan-400 focus:outline-none text-lg transition-all duration-300"
                  placeholder="Your name"
                />
              </div>
              <div>
                <label className="block text-white font-bold mb-4 text-xl">Email</label>
                <input 
                  type="email" 
                  className="w-full p-5 bg-gray-700/50 border border-gray-600/50 rounded-2xl text-white placeholder-gray-400 focus:border-cyan-400 focus:outline-none text-lg transition-all duration-300"
                  placeholder="your@email.com"
                />
              </div>
            </div>
            
            <div>
              <label className="block text-white font-bold mb-4 text-xl">Message</label>
              <textarea 
                rows={8}
                className="w-full p-5 bg-gray-700/50 border border-gray-600/50 rounded-2xl text-white placeholder-gray-400 focus:border-cyan-400 focus:outline-none text-lg transition-all duration-300"
                placeholder="Tell us about your celebration needs..."
              />
            </div>
            
            <button 
              type="submit"
              className="w-full bg-gradient-to-r from-cyan-500 to-purple-500 text-white py-6 rounded-2xl font-black text-2xl hover:from-cyan-400 hover:to-purple-400 transition-all transform hover:scale-105 shadow-2xl"
            >
              Send Message
            </button>
          </form>
        </div>
      </div>
    </div>
  </div>
)

// Main App Component
function App() {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Check if user is logged in
    const savedUser = localStorage.getItem('user')
    if (savedUser) {
      setUser(JSON.parse(savedUser))
    }
    setLoading(false)
  }, [])

  const handleLogin = (userData) => {
    setUser(userData)
    localStorage.setItem('user', JSON.stringify(userData))
  }

  const handleLogout = () => {
    setUser(null)
    localStorage.removeItem('user')
    // Call logout API
    fetch('http://127.0.0.1:8000/api/users/logout_user/', {
      method: 'POST',
      credentials: 'include'
    })
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-900 flex items-center justify-center">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-cyan-400"></div>
      </div>
    )
  }

  return (
    <Router>
      <Routes>
        <Route path="/" element={<Home user={user} onLogout={handleLogout} />} />
        <Route path="/login" element={<Login onLogin={handleLogin} />} />
        <Route path="/signup" element={<Signup onSignup={handleLogin} />} />
        <Route path="/wizard" element={<Wizard user={user} onLogout={handleLogout} />} />
        <Route path="/catalog" element={<Catalog user={user} onLogout={handleLogout} />} />
        <Route path="/pricing" element={<Pricing user={user} onLogout={handleLogout} />} />
        <Route path="/contact" element={<Contact user={user} onLogout={handleLogout} />} />
      </Routes>
    </Router>
  )
}

export default App