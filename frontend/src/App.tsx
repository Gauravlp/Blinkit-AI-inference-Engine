// src/App.tsx
import { useState, useEffect } from 'react';


interface Product {
  id: string;
  name: string;
  category: string;
  price: number;
  image: string;
  rating: number;
}

interface LayoutSection {
  job: string;
  products: Product[];
}

interface InferredContext {
  context: string;
  context_id: string;
  confidence: number;
  reason: string;
  source: string;
}

interface ExperienceData {
  context: string;
  context_id: string;
  headline: string;
  subtitle: string;
  layout: LayoutSection[];
}

interface ContextDefinition {
  id: string;
  name: string;
  description: string;
  jobs: string[];
  categories: string[];
  keywords: string[];
}

// Preset profiles from data/users.json
const MOCK_PROFILES = [
  {
    id: "user_fitness",
    name: "Sarah (Fitness Goal)",
    role: "Fitness Enthusiast",
    searches: ["whey protein isolate", "gym gloves", "low calorie snacks"],
    purchases: ["High-Fiber Rolled Oats (1kg)", "Organic Creamy Peanut Butter"],
    views: ["Leakproof Shaker Bottle", "Non-Slip Yoga Mat (6mm)"]
  },
  {
    id: "user_traveller",
    name: "Rahul (Travelling Soon)",
    role: "Frequent Traveller",
    searches: ["universal adapter", "tsa lock", "mini toothpaste", "electrolyte sachets"],
    purchases: ["Baked Pita Chips", "Roasted Almonds (200g)"],
    views: ["Memory Foam Travel Pillow", "Emergency Medical Kit"]
  },
  {
    id: "user_pet",
    name: "Amit (New Puppy Parent)",
    role: "Pet Parent",
    searches: ["puppy kibble", "dog leash", "flea shampoo"],
    purchases: ["Interactive Squeaky Toy"],
    views: ["Premium Active Dog Kibble (3kg)", "Oatmeal Pet Shampoo (500ml)"]
  },
  {
    id: "user_student",
    name: "Priya (Late-night Study)",
    role: "College Student",
    searches: ["instant ramyun", "red bull pack", "gel pens", "desk lamp"],
    purchases: ["A5 Hardcover Notebook"],
    views: ["Double Shot Cold Brew Can", "Spicy Shin Ramyun Pack"]
  },
  {
    id: "user_parent",
    name: "Karan (Newborn Parent)",
    role: "New Parent",
    searches: ["newborn diapers size 1", "baby formula stage 1", "wipes sensitive"],
    purchases: ["Tear-Free Baby Shampoo (200ml)"],
    views: ["Ultra Dry Diapers (80-pack)", "Organic Apple & Banana Baby Food"]
  },
  {
    id: "user_professional",
    name: "Neha (Busy Work Week)",
    role: "Working Professional",
    searches: ["ready to eat lunch", "office coffee", "quick meal"],
    purchases: ["Microwave Butter Chicken Meal", "Double Shot Cold Brew Can"],
    views: ["Office Trail Mix (250g)", "Travel Toiletries Pack"]
  },
  {
    id: "user_home_cook",
    name: "Ravi (Weekend Cooking)",
    role: "Home Chef",
    searches: ["basmati rice", "garam masala", "fresh vegetables"],
    purchases: ["Cold-Pressed Mustard Oil (1L)", "Fresh Mixed Vegetables Pack"],
    views: ["Basmati Rice (5kg)", "Garam Masala Blend (100g)"]
  },
  {
    id: "user_host",
    name: "Meera (Hosting Friends)",
    role: "Party Host",
    searches: ["party snacks", "sparkling soda", "disposable plates"],
    purchases: ["Party Mix Snack Bowl", "Room Freshener Spray"],
    views: ["Sparkling Lemon Soda (6-pack)", "Disposable Party Plates (20-pack)"]
  },
  {
    id: "user_moved",
    name: "Arjun (Just Moved In)",
    role: "New Tenant",
    searches: ["storage bins", "floor cleaner", "non stick pan"],
    purchases: ["Multi-Surface Floor Cleaner (1L)", "Modular Storage Bins (Set of 3)"],
    views: ["Non-Stick Frying Pan (24cm)", "Multi-Surface Floor Cleaner (1L)"]
  },
  {
    id: "user_festival",
    name: "Deepa (Diwali Prep)",
    role: "Festival Planner",
    searches: ["diwali sweets", "diya lights", "gift hamper"],
    purchases: ["Assorted Mithai Box (500g)"],
    views: ["LED Diya String Lights", "Festive Gift Hamper"]
  }
];

export default function App() {
  const [searches, setSearches] = useState('');
  const [purchases, setPurchases] = useState('');
  const [views, setViews] = useState('');

  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [activeProfile, setActiveProfile] = useState<string | null>(null);

  const [inferred, setInferred] = useState<InferredContext | null>(null);
  const [experience, setExperience] = useState<ExperienceData | null>(null);
  const [supportedContexts, setSupportedContexts] = useState<ContextDefinition[]>([]);
  const [allProducts, setAllProducts] = useState<Product[]>([]);

  const API_BASE = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1'
    ? 'http://localhost:8000/api'
    : '/api';

  // Load supported contexts on startup
  useEffect(() => {
    fetch(`${API_BASE}/contexts`)
      .then((res) => {
        if (!res.ok) throw new Error('Failed to load contexts');
        return res.json();
      })
      .then((data) => setSupportedContexts(data))
      .catch((err) => console.error(err));

    // Fetch products list for default catalog rendering
    fetch(`${API_BASE}/experience`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ searches: [], purchases: [], views: [] })
    })
      .then((res) => res.json())
      .then((data) => {
        // Flatten layout products for default display
        const prods: Product[] = [];
        data.experience.layout.forEach((sec: LayoutSection) => {
          sec.products.forEach((p) => {
            if (!prods.find((x) => x.id === p.id)) {
              prods.push(p);
            }
          });
        });
        setAllProducts(prods.slice(0, 16));
      })
      .catch((err) => console.error(err));
  }, []);

  const handleSelectProfile = (profile: typeof MOCK_PROFILES[0]) => {
    setActiveProfile(profile.id);
    setSearches(profile.searches.join(', '));
    setPurchases(profile.purchases.join(', '));
    setViews(profile.views.join(', '));
    triggerInference(profile.searches, profile.purchases, profile.views);
  };

  const handleCustomRun = () => {
    setActiveProfile(null);
    const searchList = searches.split(',').map((s) => s.trim()).filter(Boolean);
    const purchaseList = purchases.split(',').map((s) => s.trim()).filter(Boolean);
    const viewList = views.split(',').map((s) => s.trim()).filter(Boolean);
    triggerInference(searchList, purchaseList, viewList);
  };

  const triggerInference = (sList: string[], pList: string[], vList: string[]) => {
    setIsLoading(true);
    setError(null);

    fetch(`${API_BASE}/experience`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        searches: sList,
        purchases: pList,
        views: vList
      })
    })
      .then((res) => {
        if (!res.ok) throw new Error('API returned an error');
        return res.json();
      })
      .then((data) => {
        setInferred(data.inferred);
        setExperience(data.experience);
      })
      .catch((err) => {
        setError(err.message || 'Failed to connect to backend server');
        setInferred(null);
        setExperience(null);
      })
      .finally(() => {
        setIsLoading(false);
      });
  };

  const resetAll = () => {
    setSearches('');
    setPurchases('');
    setViews('');
    setActiveProfile(null);
    setInferred(null);
    setExperience(null);
    setError(null);
  };

  // Dynamic colors for context hero banners
  const getBannerGradient = (id: string) => {
    switch (id) {
      case 'traveller': return 'from-indigo-600 to-blue-500';
      case 'pet_parent': return 'from-rose-500 to-pink-500';
      case 'fitness_journey': return 'from-emerald-600 to-teal-500';
      case 'student': return 'from-sky-600 to-violet-500';
      case 'new_parent': return 'from-teal-500 to-cyan-400';
      case 'working_professional': return 'from-slate-700 to-slate-900';
      case 'home_cook': return 'from-amber-600 to-orange-500';
      case 'host': return 'from-violet-600 to-fuchsia-500';
      case 'recently_moved': return 'from-cyan-600 to-blue-500';
      case 'festival_shopper': return 'from-red-600 to-amber-500';
      default: return 'from-green-600 to-emerald-500';
    }
  };

  const getSourceStyle = (source: string) => {
    switch (source.toLowerCase()) {
      case 'gemini': return 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20';
      case 'groq': return 'bg-purple-500/10 text-purple-400 border border-purple-500/20';
      default: return 'bg-slate-500/10 text-slate-400 border border-slate-500/20';
    }
  };

  return (
    <div className="min-h-screen bg-[#0b0c10] font-sans text-slate-300">
      {/* Top Header */}
      <header className="border-b border-slate-800 bg-[#0b0c10]/80 backdrop-blur sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <span className="text-2xl font-black tracking-tight text-white font-outfit flex items-center">
              blink<span className="text-yellow-400">it</span>
              <span className="ml-2 px-2 py-0.5 text-xs bg-slate-800 border border-slate-700 text-slate-400 rounded-md font-mono font-normal">
                AI Engine
              </span>
            </span>
          </div>
          <div className="flex items-center space-x-4">
            <span className="text-xs text-slate-500 font-mono">Status: Connected</span>
            <div className="w-2.5 h-2.5 bg-emerald-500 rounded-full animate-pulse"></div>
          </div>
        </div>
      </header>

      {/* Main Container */}
      <main className="max-w-7xl mx-auto px-6 py-8 grid grid-cols-1 lg:grid-cols-12 gap-8">
        
        {/* Left Side: Controls & Console */}
        <section className="lg:col-span-5 space-y-6">
          
          {/* Section 1: Presets Selector */}
          <div className="bg-[#1f2833] border border-slate-800 rounded-2xl p-6 shadow-xl">
            <h2 className="text-lg font-bold text-white font-outfit mb-3">Simulate User Profile</h2>
            <p className="text-xs text-slate-400 mb-4">Click a mock profile to populate and auto-run behavioral signals.</p>
            
            <div className="grid grid-cols-2 gap-2.5">
              {MOCK_PROFILES.map((profile) => (
                <button
                  key={profile.id}
                  onClick={() => handleSelectProfile(profile)}
                  className={`text-left p-3 rounded-xl border text-xs transition duration-200 ${
                    activeProfile === profile.id
                      ? 'bg-yellow-400/10 border-yellow-400 text-yellow-300'
                      : 'bg-[#151c24] border-slate-800 hover:border-slate-700 text-slate-300'
                  }`}
                >
                  <div className="font-semibold truncate">{profile.name}</div>
                  <div className="text-[10px] text-slate-500 mt-0.5">{profile.role}</div>
                </button>
              ))}
            </div>
          </div>

          {/* Section 2: Custom Behaviour Simulator */}
          <div className="bg-[#1f2833] border border-slate-800 rounded-2xl p-6 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h2 className="text-lg font-bold text-white font-outfit">Behaviour Signal Console</h2>
              {(searches || purchases || views) && (
                <button onClick={resetAll} className="text-xs text-slate-400 hover:text-white transition">
                  Reset
                </button>
              )}
            </div>

            <div className="space-y-3.5">
              <div>
                <label className="block text-xs font-semibold text-slate-400 mb-1.5 uppercase tracking-wider">Searches (Comma separated)</label>
                <input
                  type="text"
                  value={searches}
                  onChange={(e) => setSearches(e.target.value)}
                  placeholder="e.g. gym gloves, protein, energy drink"
                  className="w-full bg-[#151c24] border border-slate-800 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-yellow-400 transition text-white"
                />
              </div>

              <div>
                <label className="block text-xs font-semibold text-slate-400 mb-1.5 uppercase tracking-wider">Purchases</label>
                <input
                  type="text"
                  value={purchases}
                  onChange={(e) => setPurchases(e.target.value)}
                  placeholder="e.g. Oats, Peanut Butter"
                  className="w-full bg-[#151c24] border border-slate-800 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-yellow-400 transition text-white"
                />
              </div>

              <div>
                <label className="block text-xs font-semibold text-slate-400 mb-1.5 uppercase tracking-wider">Recently Viewed</label>
                <input
                  type="text"
                  value={views}
                  onChange={(e) => setViews(e.target.value)}
                  placeholder="e.g. Shaker Bottle, Yoga Mat"
                  className="w-full bg-[#151c24] border border-slate-800 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-yellow-400 transition text-white"
                />
              </div>
            </div>

            <button
              onClick={handleCustomRun}
              disabled={isLoading || (!searches && !purchases && !views)}
              className="w-full bg-yellow-400 hover:bg-yellow-500 text-slate-950 font-bold py-3.5 px-4 rounded-xl transition duration-200 text-sm disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {isLoading ? 'Processing Inference...' : 'Run Context Inference'}
            </button>
          </div>

          {/* Section 3: AI Explainability Panel */}
          <div className="bg-[#1f2833] border border-slate-800 rounded-2xl p-6 shadow-xl">
            <h2 className="text-lg font-bold text-white font-outfit mb-3">AI Explainability Panel</h2>
            
            {error && (
              <div className="bg-red-500/10 border border-red-500/20 text-red-400 p-4 rounded-xl text-xs">
                {error}
              </div>
            )}

            {!inferred && !isLoading && !error && (
              <div className="text-center py-8 text-slate-500 text-xs">
                <svg className="w-10 h-10 mx-auto mb-2 text-slate-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                </svg>
                Inference results and reasoning will display here once triggered.
              </div>
            )}

            {isLoading && (
              <div className="flex flex-col items-center justify-center py-10 space-y-3">
                <div className="w-8 h-8 border-4 border-yellow-400 border-t-transparent rounded-full animate-spin"></div>
                <span className="text-xs text-slate-400">Analysing user behaviour...</span>
              </div>
            )}

            {inferred && !isLoading && (
              <div className="space-y-4">
                <div className="flex items-start justify-between">
                  <div>
                    <div className="text-2xl font-black text-white font-outfit">{inferred.context}</div>
                    <div className="text-xs text-slate-500 mt-0.5">Inferred Life Context</div>
                  </div>
                  <span className={`px-2.5 py-1 text-[10px] uppercase font-mono font-bold rounded-md ${getSourceStyle(inferred.source)}`}>
                    Source: {inferred.source}
                  </span>
                </div>

                {/* Confidence Bar */}
                <div className="space-y-1.5">
                  <div className="flex justify-between text-xs font-semibold">
                    <span className="text-slate-400">Confidence Score</span>
                    <span className="text-yellow-400">{Math.round(inferred.confidence * 100)}%</span>
                  </div>
                  <div className="w-full bg-[#151c24] h-2 rounded-full overflow-hidden">
                    <div
                      className="bg-yellow-400 h-full rounded-full transition-all duration-500"
                      style={{ width: `${inferred.confidence * 100}%` }}
                    ></div>
                  </div>
                </div>

                {/* Reason box */}
                <div className="bg-[#151c24] border border-slate-800 rounded-xl p-4">
                  <div className="text-xs font-semibold text-slate-400 mb-1.5 uppercase tracking-wider">AI Reasoning Quote</div>
                  <p className="text-xs text-slate-300 italic leading-relaxed">
                    "{inferred.reason}"
                  </p>
                </div>
              </div>
            )}
          </div>

        </section>

        {/* Right Side: Home Feed Preview */}
        <section className="lg:col-span-7 space-y-6">
          
          {/* Header title */}
          <div className="flex items-center justify-between">
            <h2 className="text-xl font-extrabold text-white font-outfit">Personalized Homepage</h2>
            {experience && (
              <span className="text-xs text-slate-400">
                Tailored for: <strong className="text-white">{experience.context}</strong>
              </span>
            )}
          </div>

          {/* Feed Preview Panel */}
          <div className="bg-[#151c24] border border-slate-800 rounded-3xl overflow-hidden min-h-[600px] shadow-2xl">
            
            {/* Banner Section */}
            {experience ? (
              <div className={`p-8 bg-gradient-to-r ${getBannerGradient(experience.context_id)} text-white relative`}>
                <div className="relative z-10 max-w-lg space-y-2">
                  <span className="bg-white/20 backdrop-blur text-[10px] uppercase tracking-widest font-black px-2 py-0.5 rounded-full">
                    Contextual Spotlight
                  </span>
                  <h1 className="text-3xl font-black tracking-tight font-outfit leading-none py-1">
                    {experience.headline}
                  </h1>
                  <p className="text-xs text-white/80 leading-relaxed font-medium">
                    {experience.subtitle}
                  </p>
                </div>
                {/* Decorative background shape */}
                <div className="absolute right-0 bottom-0 w-32 h-32 bg-white/10 rounded-full translate-x-12 translate-y-12 blur-2xl"></div>
              </div>
            ) : (
              <div className="p-8 bg-gradient-to-r from-green-600 to-emerald-500 text-white relative">
                <div className="relative z-10 max-w-lg space-y-2">
                  <span className="bg-white/20 backdrop-blur text-[10px] uppercase tracking-widest font-black px-2 py-0.5 rounded-full">
                    Default Homepage
                  </span>
                  <h1 className="text-3xl font-black tracking-tight font-outfit leading-none py-1">
                    Welcome to blinkit
                  </h1>
                  <p className="text-xs text-white/80 leading-relaxed font-medium">
                    Groceries, snacks, pet essentials, and household supplies delivered to your door in 10 minutes.
                  </p>
                </div>
              </div>
            )}

            {/* Products List */}
            <div className="p-6 space-y-8">
              
              {experience ? (
                // Grouped by User Jobs
                experience.layout.map((section) => (
                  <div key={section.job} className="space-y-4">
                    <div className="border-l-4 border-yellow-400 pl-3">
                      <h3 className="text-sm font-bold text-white uppercase tracking-wider font-outfit">{section.job}</h3>
                    </div>
                    
                    <div className="grid grid-cols-2 sm:grid-cols-3 gap-4">
                      {section.products.map((product) => (
                        <div key={product.id} className="bg-[#1f2833] border border-slate-800/80 rounded-2xl p-3 flex flex-col justify-between hover:border-slate-700 transition group">
                          <div className="space-y-2">
                            <div className="w-full aspect-square rounded-xl bg-[#151c24] overflow-hidden relative">
                              <img
                                src={product.image}
                                alt={product.name}
                                className="w-full h-full object-cover group-hover:scale-105 transition duration-300"
                              />
                              <span className="absolute top-1.5 left-1.5 text-[8px] bg-slate-900/80 backdrop-blur text-yellow-400 font-bold px-1.5 py-0.5 rounded">
                                ★ {product.rating}
                              </span>
                            </div>
                            <div className="text-xs font-semibold text-white line-clamp-2 h-8 leading-snug">
                              {product.name}
                            </div>
                          </div>
                          
                          <div className="flex items-center justify-between mt-3">
                            <span className="text-xs font-bold text-slate-200">₹{product.price}</span>
                            <button className="bg-emerald-500 hover:bg-emerald-600 text-white font-extrabold text-[10px] px-3.5 py-1.5 rounded-lg transition">
                              ADD
                            </button>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                ))
              ) : (
                // Default Home Catalog Grid
                <div className="space-y-4">
                  <div className="border-l-4 border-slate-700 pl-3">
                    <h3 className="text-sm font-bold text-white uppercase tracking-wider font-outfit">Featured Products</h3>
                  </div>

                  <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-4">
                    {allProducts.map((product) => (
                      <div key={product.id} className="bg-[#1f2833] border border-slate-800/80 rounded-2xl p-3 flex flex-col justify-between hover:border-slate-700 transition group">
                        <div className="space-y-2">
                          <div className="w-full aspect-square rounded-xl bg-[#151c24] overflow-hidden relative">
                            <img
                              src={product.image}
                              alt={product.name}
                              className="w-full h-full object-cover group-hover:scale-105 transition duration-300"
                            />
                            <span className="absolute top-1.5 left-1.5 text-[8px] bg-slate-900/80 backdrop-blur text-yellow-400 font-bold px-1.5 py-0.5 rounded">
                              ★ {product.rating}
                            </span>
                          </div>
                          <div className="text-xs font-semibold text-white line-clamp-2 h-8 leading-snug">
                            {product.name}
                          </div>
                        </div>

                        <div className="flex items-center justify-between mt-3">
                          <span className="text-xs font-bold text-slate-200">₹{product.price}</span>
                          <button className="bg-emerald-500 hover:bg-emerald-600 text-white font-extrabold text-[10px] px-3.5 py-1.5 rounded-lg transition">
                            ADD
                          </button>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

            </div>
          </div>

        </section>

      </main>
      
      {/* Bottom section: Supported Contexts list */}
      <footer className="border-t border-slate-800 bg-[#151c24] mt-12 py-8">
        <div className="max-w-7xl mx-auto px-6 text-center space-y-4">
          <div className="text-xs font-semibold text-slate-500 uppercase tracking-widest">Supported Life Contexts</div>
          <div className="flex flex-wrap justify-center gap-2">
            {supportedContexts.map((ctx) => (
              <span
                key={ctx.id}
                title={ctx.description}
                className="bg-[#0b0c10] border border-slate-800 hover:border-slate-700 text-slate-400 text-xs px-3.5 py-1.5 rounded-xl cursor-default transition"
              >
                {ctx.name}
              </span>
            ))}
          </div>
          <div className="text-[10px] text-slate-600 font-mono mt-4">
            Blinkit Life Context Intelligence Platform • MVP Version 1.0.0
          </div>
        </div>
      </footer>
    </div>
  );
}
