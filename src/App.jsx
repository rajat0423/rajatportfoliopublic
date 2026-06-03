import React, { useState, useEffect } from 'react';

// SVG Icons
const GithubIcon = () => (
  <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
    <path fillRule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z" clipRule="evenodd" />
  </svg>
);

const LinkedinIcon = () => (
  <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
    <path fillRule="evenodd" d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z" clipRule="evenodd" />
  </svg>
);

const MailIcon = () => (
  <svg className="w-5 h-5" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <path strokeLinecap="round" strokeLinejoin="round" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
  </svg>
);

const PhoneIcon = () => (
  <svg className="w-5 h-5" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <path strokeLinecap="round" strokeLinejoin="round" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.94.725l.548 2.2a1 1 0 01-.321.988l-1.305.98a10.582 10.582 0 004.872 4.872l.98-1.305a1 1 0 01.988-.321l2.2.548a1 1 0 01.725.94V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
  </svg>
);

const GlobeIcon = () => (
  <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <path strokeLinecap="round" strokeLinejoin="round" d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9" />
  </svg>
);

export default function App() {
  const [activeSection, setActiveSection] = useState('home');
  const [projectFilter, setProjectFilter] = useState('all');
  const [typedTitle, setTypedTitle] = useState('');
  
  // Grade predictor widget state
  const [predictedSgpa, setPredictedSgpa] = useState('7.32');
  const [grades, setGrades] = useState({
    dsa: 'A',
    webdev: 'A+',
    dbms: 'A',
    math: 'B',
  });
  
  // Contact Form state
  const [formData, setFormData] = useState({ name: '', email: '', message: '' });
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [showToast, setShowToast] = useState(false);

  // Floating background positions
  const [mousePosition, setMousePosition] = useState({ x: 0, y: 0 });

  useEffect(() => {
    const handleMouseMove = (e) => {
      setMousePosition({
        x: (e.clientX - window.innerWidth / 2) * 0.05,
        y: (e.clientY - window.innerHeight / 2) * 0.05,
      });
    };
    window.addEventListener('mousemove', handleMouseMove);
    return () => window.removeEventListener('mousemove', handleMouseMove);
  }, []);

  // Simulating typing effect for SDE / IT student
  useEffect(() => {
    const titles = ["Information Technology Student", "Full-Stack Developer", "AI Enthusiast", "SDE Aspirant"];
    let loopIndex = 0;
    let charIndex = 0;
    let currentTitle = '';
    let isDeleting = false;
    let typingSpeed = 100;

    const type = () => {
      const idx = loopIndex % titles.length;
      const fullText = titles[idx];

      if (isDeleting) {
        currentTitle = fullText.substring(0, charIndex - 1);
        charIndex--;
        typingSpeed = 50;
      } else {
        currentTitle = fullText.substring(0, charIndex + 1);
        charIndex++;
        typingSpeed = 100;
      }

      setTypedTitle(currentTitle);

      if (!isDeleting && charIndex === fullText.length) {
        typingSpeed = 2000; // Pause at end of word
        isDeleting = true;
      } else if (isDeleting && charIndex === 0) {
        isDeleting = false;
        loopIndex++;
        typingSpeed = 500; // Pause before typing next
      }

      setTimeout(type, typingSpeed);
    };

    const timer = setTimeout(type, 1000);
    return () => clearTimeout(timer);
  }, []);

  // Update SGPA simulation calculations
  useEffect(() => {
    const gradePoints = { 'A+': 10, 'A': 9, 'B+': 8, 'B': 7, 'C': 6 };
    const credits = { dsa: 4, webdev: 4, dbms: 3, math: 3 };
    
    let totalCredits = 0;
    let weightedSum = 0;
    
    Object.keys(grades).forEach((course) => {
      const g = grades[course];
      const credit = credits[course];
      const points = gradePoints[g] || 8;
      weightedSum += points * credit;
      totalCredits += credit;
    });
    
    const sgpa = (weightedSum / totalCredits).toFixed(2);
    setPredictedSgpa(sgpa);
  }, [grades]);

  const handleContactSubmit = (e) => {
    e.preventDefault();
    if (!formData.name || !formData.email || !formData.message) return;
    
    setIsSubmitting(true);
    setTimeout(() => {
      setIsSubmitting(false);
      setShowToast(true);
      setFormData({ name: '', email: '', message: '' });
      setTimeout(() => setShowToast(false), 4000);
    }, 1500);
  };

  const projects = [
    {
      id: 'lms',
      title: 'AI LMS — Aao Seekhe Live',
      description: 'A cutting-edge interactive Learning Management System powered by AI modules. Configured as a high-security monorepo featuring automated course data injectors, route-based rate limit bypass, and dynamic user certificate generators.',
      category: 'fullstack',
      tech: ['React.js', 'FastAPI', 'SQLite', 'Tailwind', 'Google OAuth'],
      github: 'https://github.com/rajat0423/AI-LMS',
      demo: 'https://aaoseekhelive.vercel.app/',
    },
    {
      id: 'buddy',
      title: 'I Am Buddy — Mental Wellness Companion',
      description: 'A comprehensive companion application supporting mental well-being. Integrates interactive anxiety-relief breathing visualizers, retro cognitive games, healing sound therapy nodes, and anonymous support logs with real-time Firebase syncing.',
      category: 'fullstack',
      tech: ['React.js', 'Firebase', 'Framer Motion', 'Recharts', 'Tailwind CSS'],
      github: 'https://github.com/rajat0423/iamBuddy',
      demo: '#',
    },
    {
      id: 'medic',
      title: 'AcuMedic — Smart Healthcare Web App',
      description: 'A modern medical consultation system that automates symptom analysis and links patients to certified doctors. Features secure role-based dashboard views, appointment scheduling grids, and smart medical reports synthesis.',
      category: 'frontend',
      tech: ['TypeScript', 'React.js', 'Tailwind CSS', 'Vite', 'REST API'],
      github: 'https://github.com/rajat0423/AcuMedic-Application',
      demo: 'https://acu-medic-application-jcbx.vercel.app/',
    },
    {
      id: 'report',
      title: 'Student Report Predictor & Analyzer',
      description: 'A Python data-science dashboard designed to parse student grade cards, automatically map performance matrices, flag weak subject areas, and generate custom-tailored study plans based on predicted outcomes.',
      category: 'python',
      tech: ['Python', 'Streamlit', 'Pandas', 'Plotly', 'DSA'],
      github: 'https://github.com/rajat0423/Student-Report-Card-Analyzer',
      demo: '#',
      widget: true, // triggers the grade calculator in the card!
    },
    {
      id: 'rasoi',
      title: 'AI-Rasoi — Intelligent Recipe Gen',
      description: 'A premium, responsive recipe search index allowing users to input available raw ingredients, specify complex dietary patterns, and obtain detailed, step-by-step Indian recipe formulations.',
      category: 'frontend',
      tech: ['TypeScript', 'React.js', 'Vite', 'Tailwind CSS'],
      github: 'https://github.com/rajat0423/AI-Recipe-Generator',
      demo: 'https://ai-rasoi-application-6ljoaafoz.vercel.app/',
    },
    {
      id: 'blood',
      title: 'BloodBank Inventory Management',
      description: 'A secure, role-based portal helping regional blood drives log active donors, keep precise inventory pools, coordinate emergency delivery schedules, and manage hospital requests.',
      category: 'backend',
      tech: ['HTML5', 'CSS3', 'JavaScript', 'Role Auth'],
      github: 'https://github.com/rajat0423/bloodbankmanagement',
      demo: '#',
    }
  ];

  const filteredProjects = projectFilter === 'all' 
    ? projects 
    : projects.filter(p => p.category === projectFilter);

  return (
    <div className="bg-cyber-dark min-h-screen text-slate-100 bg-dots relative overflow-hidden pb-16 selection:bg-blue-500 selection:text-white">
      {/* Glow Particles */}
      <div 
        className="orb orb-blue absolute rounded-full filter blur-[100px] w-96 h-96 -top-32 -left-32 opacity-30 mix-blend-screen pointer-events-none transition-transform duration-300"
        style={{ transform: `translate(${mousePosition.x * 0.8}px, ${mousePosition.y * 0.8}px)` }}
      />
      <div 
        className="orb orb-purple absolute rounded-full filter blur-[120px] w-[500px] h-[500px] top-[30%] -right-48 opacity-25 mix-blend-screen pointer-events-none transition-transform duration-300"
        style={{ transform: `translate(${mousePosition.x * -1}px, ${mousePosition.y * -1}px)` }}
      />
      <div 
        className="orb orb-pink absolute rounded-full filter blur-[90px] w-[300px] h-[300px] bottom-0 left-[20%] opacity-20 mix-blend-screen pointer-events-none transition-transform duration-300"
        style={{ transform: `translate(${mousePosition.x * 0.5}px, ${mousePosition.y * 0.5}px)` }}
      />

      {/* Floating Navbar */}
      <header className="fixed top-4 left-1/2 -translate-x-1/2 w-[90%] max-w-5xl z-50 transition-all duration-300">
        <nav className="glassmorphism glassmorphism-glow-blue px-6 py-4 rounded-2xl flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-tr from-blue-500 via-purple-500 to-pink-500 flex items-center justify-center font-bold text-white text-lg shadow-lg shadow-blue-500/20">
              R
            </div>
            <span className="font-bold text-lg tracking-wide bg-gradient-to-r from-white via-slate-200 to-slate-400 bg-clip-text text-transparent">
              Rajat Tripathi
            </span>
          </div>

          <div className="hidden md:flex items-center gap-6">
            {['home', 'skills', 'projects', 'experience', 'contact'].map((sect) => (
              <a
                key={sect}
                href={`#${sect}`}
                onClick={() => setActiveSection(sect)}
                className={`text-sm font-medium tracking-wide capitalize transition-colors duration-300 ${
                  activeSection === sect ? 'text-blue-400' : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                {sect}
              </a>
            ))}
          </div>

          <div>
            <a 
              href="#contact" 
              className="text-xs font-bold uppercase tracking-wider px-4 py-2 rounded-xl bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 text-white shadow-lg shadow-purple-500/20 transition-all duration-300"
            >
              Hire Me
            </a>
          </div>
        </nav>
      </header>

      {/* Hero Section */}
      <section id="home" className="pt-32 min-h-screen flex flex-col justify-center items-center px-6">
        <div className="max-w-4xl text-center flex flex-col items-center">
          {/* Tag */}
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full border border-blue-500/30 bg-blue-500/5 text-blue-400 text-xs font-semibold uppercase tracking-wider mb-6 animate-pulse-slow">
            <span className="w-2 h-2 rounded-full bg-blue-400 animate-ping"></span>
            Available for SDE Roles
          </div>

          {/* Title */}
          <h1 className="text-5xl md:text-7xl font-extrabold tracking-tight text-white mb-6">
            Hi, I'm <span className="bg-gradient-to-r from-blue-400 via-purple-400 to-pink-500 bg-clip-text text-transparent">Rajat Tripathi</span>
          </h1>

          {/* Typing Subtitle */}
          <div className="min-h-[40px] mb-8">
            <span className="text-xl md:text-2xl font-semibold text-slate-300">
              {typedTitle}
            </span>
            <span className="text-blue-500 text-2xl font-bold animate-ping">|</span>
          </div>

          {/* Resume Bio */}
          <p className="text-base md:text-lg text-slate-400 max-w-2xl mb-10 leading-relaxed">
            I am a pre-final year B.Tech student in **Information Technology** at **Rajkiya Engineering College Banda**. I architect modular full-stack code, optimize SQLite database performance, and engineer elegant frontend systems. Dedicated to building robust software that makes an impact.
          </p>

          {/* Socials & Actions */}
          <div className="flex flex-wrap items-center justify-center gap-6 mb-12">
            <a 
              href="#projects" 
              className="px-6 py-3 rounded-xl bg-blue-600 hover:bg-blue-500 text-white font-bold transition-all duration-300 shadow-lg shadow-blue-500/20 flex items-center"
            >
              Explore Projects
              <svg className="w-4 h-4 ml-2" fill="none" stroke="currentColor" strokeWidth="2.5" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path strokeLinecap="round" strokeLinejoin="round" d="M19 13l-7 7-7-7m14-6l-7 7-7-7" />
              </svg>
            </a>
            <a 
              href="#contact" 
              className="px-6 py-3 rounded-xl border border-slate-700 hover:border-slate-500 bg-slate-900/35 hover:bg-slate-900/60 font-semibold text-slate-300 transition-all duration-300"
            >
              Contact Me
            </a>
          </div>

          {/* Social Icons floating */}
          <div className="flex gap-4">
            <a href="https://github.com/rajat0423" target="_blank" rel="noreferrer" className="w-11 h-11 rounded-xl glassmorphism flex items-center justify-center text-slate-400 hover:text-white hover:border-blue-500/40 hover:shadow-lg hover:shadow-blue-500/10 transition-all duration-300">
              <GithubIcon />
            </a>
            <a href="https://www.linkedin.com/in/rajat-tripathi-a048a5295/" target="_blank" rel="noreferrer" className="w-11 h-11 rounded-xl glassmorphism flex items-center justify-center text-slate-400 hover:text-white hover:border-blue-500/40 hover:shadow-lg hover:shadow-blue-500/10 transition-all duration-300">
              <LinkedinIcon />
            </a>
            <a href="mailto:trajat905@gmail.com" className="w-11 h-11 rounded-xl glassmorphism flex items-center justify-center text-slate-400 hover:text-white hover:border-blue-500/40 hover:shadow-lg hover:shadow-blue-500/10 transition-all duration-300">
              <MailIcon />
            </a>
            <a href="tel:+918382930965" className="w-11 h-11 rounded-xl glassmorphism flex items-center justify-center text-slate-400 hover:text-white hover:border-blue-500/40 hover:shadow-lg hover:shadow-blue-500/10 transition-all duration-300">
              <PhoneIcon />
            </a>
          </div>
        </div>
      </section>

      {/* Skills Section */}
      <section id="skills" className="py-24 px-6 max-w-5xl mx-auto scroll-mt-20">
        <div className="text-center mb-16">
          <h2 className="text-3xl md:text-4xl font-extrabold text-white mb-4">
            My <span className="bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">Core Arsenal</span>
          </h2>
          <p className="text-slate-400 max-w-lg mx-auto">
            A snapshot of my programming languages, frameworks, databases, and core concepts.
          </p>
        </div>

        <div className="grid md:grid-cols-2 gap-8">
          {/* Tech Competencies */}
          <div className="glassmorphism glassmorphism-glow-blue p-8 rounded-3xl">
            <h3 className="text-xl font-bold text-white mb-6 flex items-center gap-2">
              <span className="w-2 h-4 rounded-full bg-blue-500"></span>
              Engineering Skills
            </h3>

            <div className="space-y-6">
              {[
                { name: 'Data Structures & Algorithms', percentage: 92, color: 'from-blue-600 to-blue-400' },
                { name: 'Python (Pandas, Plotly, automation)', percentage: 90, color: 'from-blue-500 to-purple-500' },
                { name: 'React.js & Tailwind CSS', percentage: 88, color: 'from-purple-500 to-pink-500' },
                { name: 'FastAPI & REST APIs', percentage: 86, color: 'from-blue-500 to-emerald-500' },
                { name: 'Java & C/C++', percentage: 85, color: 'from-pink-500 to-red-500' },
                { name: 'TypeScript', percentage: 82, color: 'from-blue-600 to-purple-500' },
              ].map((skill) => (
                <div key={skill.name}>
                  <div className="flex justify-between text-sm font-semibold mb-2">
                    <span className="text-slate-300">{skill.name}</span>
                    <span className="text-blue-400">{skill.percentage}%</span>
                  </div>
                  <div className="w-full bg-slate-900/60 h-2.5 rounded-full overflow-hidden border border-slate-800">
                    <div 
                      className={`h-full bg-gradient-to-r ${skill.color} rounded-full transition-all duration-1000`} 
                      style={{ width: `${skill.percentage}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Academic Profile */}
          <div className="flex flex-col gap-6">
            {/* Core Concepts */}
            <div className="glassmorphism glassmorphism-glow-purple p-8 rounded-3xl flex-1">
              <h3 className="text-xl font-bold text-white mb-6 flex items-center gap-2">
                <span className="w-2 h-4 rounded-full bg-purple-500"></span>
                Core Computer Science Concepts
              </h3>
              <div className="flex flex-wrap gap-3">
                {['OOPs', 'DBMS', 'Operating Systems', 'Computer Networks', 'Data Analysis', 'Git & GitHub', 'SQLite', 'PostgreSQL', 'Docker', 'Vercel Deployment', 'Render Cloud Hosting'].map((concept) => (
                  <span 
                    key={concept} 
                    className="px-4 py-2 text-xs font-semibold rounded-xl border border-slate-700/50 bg-slate-900/40 text-slate-300 hover:border-purple-500/40 hover:text-white transition-all duration-300"
                  >
                    {concept}
                  </span>
                ))}
              </div>
            </div>

            {/* Academic stats */}
            <div className="glassmorphism glassmorphism-glow-pink p-8 rounded-3xl">
              <h3 className="text-xl font-bold text-white mb-6 flex items-center gap-2">
                <span className="w-2 h-4 rounded-full bg-pink-500"></span>
                Academic Benchmarks
              </h3>
              <div className="space-y-4">
                <div className="flex items-center justify-between border-b border-slate-800/60 pb-3">
                  <div>
                    <h4 className="text-sm font-bold text-white">B.Tech in Information Technology</h4>
                    <p className="text-xs text-slate-500">Rajkiya Engineering College Banda</p>
                  </div>
                  <div className="text-right">
                    <span className="px-3 py-1 rounded-lg bg-pink-500/10 border border-pink-500/25 text-pink-400 text-xs font-bold">CGPA: 7.32</span>
                  </div>
                </div>
                <div className="flex items-center justify-between border-b border-slate-800/60 pb-3">
                  <div>
                    <h4 className="text-sm font-bold text-white">Class 12 (CBSE)</h4>
                    <p className="text-xs text-slate-500">St. Xavier's School Salimpur</p>
                  </div>
                  <div className="text-right">
                    <span className="px-3 py-1 rounded-lg bg-pink-500/10 border border-pink-500/25 text-pink-400 text-xs font-bold">91.3%</span>
                  </div>
                </div>
                <div className="flex items-center justify-between">
                  <div>
                    <h4 className="text-sm font-bold text-white">Class 10 (ICSE)</h4>
                    <p className="text-xs text-slate-500">Little Flower School Salimpur</p>
                  </div>
                  <div className="text-right">
                    <span className="px-3 py-1 rounded-lg bg-pink-500/10 border border-pink-500/25 text-pink-400 text-xs font-bold">91.0%</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Projects Section */}
      <section id="projects" className="py-24 px-6 max-w-6xl mx-auto scroll-mt-20">
        <div className="text-center mb-16">
          <h2 className="text-3xl md:text-4xl font-extrabold text-white mb-4">
            Featured <span className="bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">Innovations</span>
          </h2>
          <p className="text-slate-400 max-w-lg mx-auto">
            Explore my work, codebases, and try the interactive performance predictor below!
          </p>

          {/* Filters */}
          <div className="flex flex-wrap justify-center gap-3 mt-8">
            {[
              { id: 'all', label: 'All Projects' },
              { id: 'fullstack', label: 'Full Stack' },
              { id: 'frontend', label: 'React / Frontend' },
              { id: 'python', label: 'Python / Analytics' },
            ].map(tab => (
              <button
                key={tab.id}
                onClick={() => setProjectFilter(tab.id)}
                className={`px-4 py-2 rounded-xl text-xs font-bold tracking-wide transition-all duration-300 ${
                  projectFilter === tab.id 
                    ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/25' 
                    : 'glassmorphism text-slate-400 hover:text-white'
                }`}
              >
                {tab.label}
              </button>
            ))}
          </div>
        </div>

        {/* Project Cards Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredProjects.map((project) => (
            <div 
              key={project.id} 
              className={`glassmorphism rounded-3xl overflow-hidden flex flex-col justify-between border border-slate-800 transition-all duration-500 hover:-translate-y-2 ${
                project.category === 'fullstack' ? 'hover:border-blue-500/45 hover:shadow-[0_0_30px_rgba(59,130,246,0.18)]' :
                project.category === 'frontend' ? 'hover:border-purple-500/45 hover:shadow-[0_0_30px_rgba(139,92,246,0.18)]' :
                project.category === 'python' ? 'hover:border-pink-500/45 hover:shadow-[0_0_30px_rgba(236,72,153,0.18)]' :
                'hover:border-emerald-500/45 hover:shadow-[0_0_30px_rgba(16,185,129,0.18)]'
              } ${
                project.widget ? 'md:col-span-2 lg:col-span-2' : ''
              }`}
            >
              <div className="p-6">
                {/* Header */}
                <div className="flex items-center justify-between mb-4">
                  <span className="px-3 py-1 rounded-lg bg-blue-500/10 border border-blue-500/25 text-blue-400 text-xs font-bold uppercase tracking-wider">
                    {project.category}
                  </span>
                  <div className="flex items-center gap-2">
                    <a href={project.github} target="_blank" rel="noreferrer" className="text-slate-400 hover:text-white transition-colors duration-300">
                      <GithubIcon />
                    </a>
                  </div>
                </div>

                {/* Title */}
                <h3 className="text-xl font-bold text-white mb-3 hover:text-blue-400 transition-colors duration-300">
                  {project.title}
                </h3>

                {/* Desc */}
                <p className="text-slate-400 text-sm leading-relaxed mb-6">
                  {project.description}
                </p>

                {/* Interactive Grade Card Widget (Student Performance Predictor) */}
                {project.widget && (
                  <div className="mb-6 p-5 rounded-2xl bg-slate-950/80 border border-slate-800">
                    <h4 className="text-xs font-bold uppercase text-purple-400 tracking-wider mb-4 flex items-center gap-1">
                      <span className="w-1.5 h-1.5 rounded-full bg-purple-500 animate-ping"></span>
                      Interactive Predictor (Try It!)
                    </h4>
                    <div className="grid grid-cols-2 gap-4">
                      <div>
                        <label className="block text-[10px] text-slate-500 font-bold uppercase mb-1">DSA Grade</label>
                        <select 
                          value={grades.dsa} 
                          onChange={(e) => setGrades({...grades, dsa: e.target.value})}
                          className="w-full bg-slate-900 border border-slate-800 text-xs text-white rounded-lg p-2 focus:border-blue-500 outline-none"
                        >
                          {['A+', 'A', 'B+', 'B', 'C'].map(g => <option key={g} value={g}>{g}</option>)}
                        </select>
                      </div>
                      <div>
                        <label className="block text-[10px] text-slate-500 font-bold uppercase mb-1">Web Dev Grade</label>
                        <select 
                          value={grades.webdev} 
                          onChange={(e) => setGrades({...grades, webdev: e.target.value})}
                          className="w-full bg-slate-900 border border-slate-800 text-xs text-white rounded-lg p-2 focus:border-blue-500 outline-none"
                        >
                          {['A+', 'A', 'B+', 'B', 'C'].map(g => <option key={g} value={g}>{g}</option>)}
                        </select>
                      </div>
                      <div>
                        <label className="block text-[10px] text-slate-500 font-bold uppercase mb-1">DBMS Grade</label>
                        <select 
                          value={grades.dbms} 
                          onChange={(e) => setGrades({...grades, dbms: e.target.value})}
                          className="w-full bg-slate-900 border border-slate-800 text-xs text-white rounded-lg p-2 focus:border-blue-500 outline-none"
                        >
                          {['A+', 'A', 'B+', 'B', 'C'].map(g => <option key={g} value={g}>{g}</option>)}
                        </select>
                      </div>
                      <div>
                        <label className="block text-[10px] text-slate-500 font-bold uppercase mb-1">Math Grade</label>
                        <select 
                          value={grades.math} 
                          onChange={(e) => setGrades({...grades, math: e.target.value})}
                          className="w-full bg-slate-900 border border-slate-800 text-xs text-white rounded-lg p-2 focus:border-blue-500 outline-none"
                        >
                          {['A+', 'A', 'B+', 'B', 'C'].map(g => <option key={g} value={g}>{g}</option>)}
                        </select>
                      </div>
                    </div>

                    <div className="mt-4 pt-3 border-t border-slate-800/80 flex items-center justify-between">
                      <span className="text-xs font-semibold text-slate-400">Predicted SGPA Output:</span>
                      <span className="text-sm font-bold text-transparent bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text">{predictedSgpa} / 10.0</span>
                    </div>
                  </div>
                )}
              </div>

              {/* Footer */}
              <div className="p-6 pt-0">
                {/* Tech tags */}
                <div className="flex flex-wrap gap-1.5 mb-6">
                  {project.tech.map((t) => (
                    <span key={t} className="px-2.5 py-1 text-[10px] font-bold rounded-md bg-slate-900/60 border border-slate-800 text-slate-400">
                      {t}
                    </span>
                  ))}
                </div>

                {/* Link */}
                {project.demo !== '#' && (
                  <a 
                    href={project.demo} 
                    target="_blank" 
                    rel="noreferrer" 
                    className="w-full py-2.5 rounded-xl border border-blue-500/20 hover:border-blue-500 bg-blue-500/5 hover:bg-blue-600/10 flex items-center justify-center text-xs font-bold text-blue-400 hover:text-white transition-all duration-300"
                  >
                    <GlobeIcon />
                    Open Live Deployment
                  </a>
                )}
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Experience & Timeline Section */}
      <section id="experience" className="py-24 px-6 max-w-4xl mx-auto scroll-mt-20">
        <div className="text-center mb-16">
          <h2 className="text-3xl md:text-4xl font-extrabold text-white mb-4">
            Leadership & <span className="bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">Positions</span>
          </h2>
          <p className="text-slate-400 max-w-lg mx-auto">
            My contributions and positions of responsibility outside of pure engineering.
          </p>
        </div>

        <div className="relative border-l border-slate-800 ml-4 md:ml-6 space-y-12">
          {/* Item 1 */}
          <div className="relative pl-8 md:pl-10">
            <span className="absolute -left-3.5 top-1.5 w-7 h-7 rounded-full bg-blue-900/80 border border-blue-500 flex items-center justify-center text-blue-400 text-xs font-bold">
              1
            </span>
            <div className="glassmorphism p-6 rounded-2xl border border-slate-800/80">
              <span className="text-[10px] font-bold tracking-wider uppercase text-blue-400">2024 - Present</span>
              <h3 className="text-lg font-bold text-white mt-1">Deputy Co-ordinator</h3>
              <h4 className="text-sm font-semibold text-slate-300">Training & Placement Cell, REC Banda</h4>
              <ul className="mt-4 space-y-2 text-sm text-slate-400 list-disc list-inside">
                <li>Coordinate local campus recruitment drives, placement workshops, and company scheduling.</li>
                <li>Organise training activities, mock assessments, and corporate liaison grids.</li>
                <li>Secure and manage databases for 200+ active candidates.</li>
              </ul>
            </div>
          </div>

          {/* Item 2 */}
          <div className="relative pl-8 md:pl-10">
            <span className="absolute -left-3.5 top-1.5 w-7 h-7 rounded-full bg-purple-900/80 border border-purple-500 flex items-center justify-center text-purple-400 text-xs font-bold">
              2
            </span>
            <div className="glassmorphism p-6 rounded-2xl border border-slate-800/80">
              <span className="text-[10px] font-bold tracking-wider uppercase text-purple-400">2024 - Present</span>
              <h3 className="text-lg font-bold text-white mt-1">Co-ordinator</h3>
              <h4 className="text-sm font-semibold text-slate-300">Web Development Club, REC Banda</h4>
              <ul className="mt-4 space-y-2 text-sm text-slate-400 list-disc list-inside">
                <li>Conduct engaging workshops covering C Programming, JavaScript, and Python for 100+ first-year students.</li>
                <li>Lead internal project Hackathons, designing prompt statements and evaluations.</li>
                <li>Manage online code directories and mentor emerging junior engineers.</li>
              </ul>
            </div>
          </div>

          {/* Item 3 */}
          <div className="relative pl-8 md:pl-10">
            <span className="absolute -left-3.5 top-1.5 w-7 h-7 rounded-full bg-pink-900/80 border border-pink-500 flex items-center justify-center text-pink-400 text-xs font-bold">
              3
            </span>
            <div className="glassmorphism p-6 rounded-2xl border border-slate-800/80">
              <span className="text-[10px] font-bold tracking-wider uppercase text-pink-400">2023 - 2027</span>
              <h3 className="text-lg font-bold text-white mt-1">B.Tech in Information Technology</h3>
              <h4 className="text-sm font-semibold text-slate-300">Rajkiya Engineering College Banda (APJAKTU)</h4>
              <p className="mt-3 text-sm text-slate-400">
                Pioneering fundamental course studies in Data Structures & Algorithms, DBMS, Operating Systems, Computer Networks, and OOP paradigms. Active member of technical circles.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Contact Section */}
      <section id="contact" className="py-24 px-6 max-w-4xl mx-auto scroll-mt-20">
        <div className="glassmorphism glassmorphism-glow-blue p-8 md:p-12 rounded-3xl border border-slate-800 relative">
          <div className="text-center mb-10">
            <h2 className="text-3xl font-extrabold text-white mb-2">Let's Connect</h2>
            <p className="text-sm text-slate-400">Interested in hiring me or collaborating on SDE projects? Drop a message!</p>
          </div>

          <form onSubmit={handleContactSubmit} className="space-y-6">
            <div className="grid md:grid-cols-2 gap-6">
              <div>
                <label className="block text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">Your Name</label>
                <input 
                  type="text" 
                  required
                  value={formData.name}
                  onChange={(e) => setFormData({...formData, name: e.target.value})}
                  placeholder="e.g. John Doe"
                  className="w-full bg-slate-950/80 border border-slate-800 focus:border-blue-500 text-sm text-white rounded-xl px-4 py-3 outline-none transition-colors duration-300"
                />
              </div>
              <div>
                <label className="block text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">Email Address</label>
                <input 
                  type="email" 
                  required
                  value={formData.email}
                  onChange={(e) => setFormData({...formData, email: e.target.value})}
                  placeholder="e.g. johndoe@example.com"
                  className="w-full bg-slate-950/80 border border-slate-800 focus:border-blue-500 text-sm text-white rounded-xl px-4 py-3 outline-none transition-colors duration-300"
                />
              </div>
            </div>
            <div>
              <label className="block text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">Message</label>
              <textarea 
                required
                rows="4"
                value={formData.message}
                onChange={(e) => setFormData({...formData, message: e.target.value})}
                placeholder="Write your details or role description..."
                className="w-full bg-slate-950/80 border border-slate-800 focus:border-blue-500 text-sm text-white rounded-xl p-4 outline-none transition-colors duration-300 resize-none"
              />
            </div>

            <button 
              type="submit" 
              disabled={isSubmitting}
              className="w-full py-4 rounded-xl bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 hover:from-blue-500 hover:to-purple-500 hover:to-pink-500 text-white font-bold tracking-wide uppercase transition-all duration-300 shadow-xl shadow-purple-500/25 flex items-center justify-center gap-2"
            >
              {isSubmitting ? (
                <span>Transmitting message...</span>
              ) : (
                <>
                  <svg className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth="2.5" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                    <path strokeLinecap="round" strokeLinejoin="round" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
                  </svg>
                  Send Message
                </>
              )}
            </button>
          </form>

          {/* Toast Notification */}
          {showToast && (
            <>
              <div className="absolute -top-6 left-1/2 -translate-x-1/2 px-6 py-3 rounded-full bg-emerald-500/10 border border-emerald-500/40 text-emerald-400 font-bold text-xs tracking-wider uppercase shadow-xl shadow-emerald-500/10 flex items-center gap-2 animate-bounce z-30">
                <svg className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth="2.5" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                Message Transmitted Successfully! 🚀
              </div>
              <div className="absolute inset-0 pointer-events-none overflow-hidden rounded-3xl z-20">
                {['🚀', '✨', '🎉', '💻', '🔥', '🏆', '🎯', '🎓'].map((emoji, idx) => (
                  <span 
                    key={idx} 
                    className="absolute text-2xl"
                    style={{
                      left: `${8 + idx * 11}%`,
                      bottom: '15px',
                      opacity: 0,
                      animation: `floatUp ${1.8 + idx * 0.2}s cubic-bezier(0.25, 1, 0.5, 1) forwards`,
                    }}
                  >
                    {emoji}
                  </span>
                ))}
              </div>
            </>
          )}
        </div>
      </section>

      {/* Footer */}
      <footer className="text-center mt-12 text-xs text-slate-500">
        <p>© 2026 Rajat Tripathi. Designed with ❤️. Code is poetry.</p>
      </footer>
    </div>
  );
}
