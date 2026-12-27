import { useCallback, useEffect, useState } from 'react';
import { MotionConfig } from 'framer-motion';
import Preloader from './components/Preloader';
import CustomCursor from './components/CustomCursor';
import Navbar from './components/Navbar';
import Hero from './components/Hero';
import Gallery from './components/Gallery';
import Plans from './components/Plans';
import Marquee from './components/Marquee';
import Process from './components/Process';
import About from './components/About';
import Contact from './components/Contact';
import Lightbox from './components/Lightbox';
import BackToTop from './components/BackToTop';
import { STUDIO_INFO } from './data/plans';

export default function App() {
  const [isDark, setIsDark] = useState(false);
  const [cursorLabel, setCursorLabel] = useState('');
  const [lightboxState, setLightboxState] = useState({ photo: null, list: [] });
  const [selectedPlan, setSelectedPlan] = useState('');

  useEffect(() => {
    try {
      const saved = localStorage.getItem('araine-theme');
      if (saved === 'dark') {
        setIsDark(true);
        document.documentElement.classList.add('dark');
      }
    } catch {
      // ignore storage errors
    }
  }, []);

  const toggleTheme = () => {
    setIsDark((prev) => {
      const next = !prev;
      document.documentElement.classList.toggle('dark', next);
      try {
        localStorage.setItem('araine-theme', next ? 'dark' : 'light');
      } catch {
        // ignore
      }
      return next;
    });
  };

  const openPhoto = useCallback((photo, list) => setLightboxState({ photo, list }), []);
  const closeLightbox = useCallback(() => setLightboxState({ photo: null, list: [] }), []);
  const navigateLightbox = useCallback(
    (nextPhoto) => setLightboxState((prev) => ({ ...prev, photo: nextPhoto })),
    []
  );

  const handleSelectPlan = (planName) => {
    setSelectedPlan(planName);
    document.getElementById('contact')?.scrollIntoView({ behavior: 'smooth' });
  };

  return (
    <MotionConfig reducedMotion="user">
      <div className="min-h-screen bg-[#FAF7F2] dark:bg-[#0E0D0C] text-[#141210] dark:text-[#FAF7F2] transition-colors duration-300">
        <Preloader />
        <CustomCursor cursorLabel={cursorLabel} />

        <Navbar isDark={isDark} toggleTheme={toggleTheme} />

        <main>
          <Hero />
          <Marquee />
          <Gallery
            onHoverImage={setCursorLabel}
            onSelectPhoto={openPhoto}
          />
          <Process />
          <Plans onSelectPlan={handleSelectPlan} />
          <About />
          <Contact selectedPlan={selectedPlan} />
        </main>

        <footer className="py-10 px-5 sm:px-8 border-t border-[#141210]/10 dark:border-[#FAF7F2]/10 bg-[#FAF7F2] dark:bg-[#0E0D0C]">
          <div className="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-[#5C554E] dark:text-neutral-400">
            <span className="font-serif text-base font-semibold text-[#141210] dark:text-[#FAF7F2]">
              {STUDIO_INFO.brand} · <span className="text-[#D92B2B] font-normal italic">{STUDIO_INFO.studioName}</span>
            </span>
            <p>© {new Date().getFullYear()} {STUDIO_INFO.photographer}. Tous droits réservés.</p>
            <a href="#accueil" className="editorial-link font-mono uppercase tracking-[0.18em] text-[11px]">
              Haut de page ↑
            </a>
          </div>
        </footer>

        <Lightbox
          photo={lightboxState.photo}
          photos={lightboxState.list}
          onClose={closeLightbox}
          onNavigate={navigateLightbox}
        />

        <BackToTop />
      </div>
    </MotionConfig>
  );
}
