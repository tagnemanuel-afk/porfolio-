import { useEffect, useState } from 'react';
import { motion, AnimatePresence, useScroll, useSpring } from 'framer-motion';
import { Menu, X, Sun, Moon, MessageCircle, Download } from 'lucide-react';
import { STUDIO_INFO } from '../data/plans';

const NAV_LINKS = [
  { href: '#galerie', label: 'Galerie' },
  { href: '#seance', label: 'La séance' },
  { href: '#plans', label: 'Tarifs' },
  { href: '#apropos', label: 'À propos' },
  { href: '#contact', label: 'Réserver' },
];

export default function Navbar({ isDark, toggleTheme }) {
  const [scrolled, setScrolled] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [activeId, setActiveId] = useState('');
  const { scrollYProgress } = useScroll();
  const progress = useSpring(scrollYProgress, { stiffness: 200, damping: 30, restDelta: 0.001 });

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 40);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  // Met en évidence la section visible à l'écran
  useEffect(() => {
    const sections = NAV_LINKS.map((l) => document.querySelector(l.href)).filter(Boolean);
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) setActiveId(`#${entry.target.id}`);
        });
      },
      { rootMargin: '-45% 0px -50% 0px' }
    );
    sections.forEach((s) => observer.observe(s));
    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    if (!mobileOpen) return undefined;
    const onKey = (e) => e.key === 'Escape' && setMobileOpen(false);
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [mobileOpen]);

  // Bouton « Installer l'app » quand le navigateur le permet
  const [installPrompt, setInstallPrompt] = useState(null);
  useEffect(() => {
    const onPrompt = (e) => {
      e.preventDefault();
      setInstallPrompt(e);
    };
    const onInstalled = () => setInstallPrompt(null);
    window.addEventListener('beforeinstallprompt', onPrompt);
    window.addEventListener('appinstalled', onInstalled);
    return () => {
      window.removeEventListener('beforeinstallprompt', onPrompt);
      window.removeEventListener('appinstalled', onInstalled);
    };
  }, []);

  const handleInstall = async () => {
    if (!installPrompt) return;
    installPrompt.prompt();
    await installPrompt.userChoice.catch(() => null);
    setInstallPrompt(null);
  };

  const solid = scrolled || mobileOpen;

  return (
    <header
      className={`fixed top-0 left-0 right-0 z-40 transition-all duration-500 ${
        solid
          ? 'bg-[#FAF7F2]/92 dark:bg-[#0E0D0C]/92 backdrop-blur-md border-b border-[#141210]/10 dark:border-[#FAF7F2]/10 py-3'
          : 'bg-transparent py-5'
      }`}
    >
      <div className="max-w-7xl mx-auto px-5 sm:px-8 flex items-center justify-between">
        {/* Brand + Real KidSmiles Logo */}
        <a href="#accueil" className="flex items-center gap-3 group">
          <div className="w-10 h-10 rounded-full bg-white p-1 shadow-sm border border-[#141210]/10 overflow-hidden flex items-center justify-center shrink-0">
            <img
              src="/icons/logo-nav.png"
              alt="KidSmiles Photography Logo"
              className="w-full h-full object-contain group-hover:scale-105 transition-transform duration-300"
            />
          </div>
          <div className="flex flex-col">
            <span
              className={`font-serif text-xl sm:text-2xl font-semibold tracking-wide whitespace-nowrap transition-colors ${
                solid ? 'text-[#141210] dark:text-[#FAF7F2]' : 'text-white'
              }`}
            >
              Araine <span className="italic font-normal text-[#D92B2B]">Photography</span>
            </span>
            <span
              className={`font-mono text-[10px] uppercase tracking-[0.26em] -mt-0.5 transition-colors ${
                solid ? 'text-[#5C554E] dark:text-neutral-400' : 'text-white/75'
              }`}
            >
              KidSmiles Studio
            </span>
          </div>
        </a>

        {/* Desktop Links */}
        <nav className="hidden lg:flex items-center gap-7 xl:gap-9" aria-label="Navigation principale">
          {NAV_LINKS.map((link) => {
            const isActive = activeId === link.href;
            return (
              <a
                key={link.href}
                href={link.href}
                aria-current={isActive ? 'true' : undefined}
                className={`relative py-1 text-xs uppercase tracking-[0.2em] font-medium transition-colors ${
                  solid
                    ? isActive
                      ? 'text-[#D92B2B]'
                      : 'text-[#141210] dark:text-[#FAF7F2] hover:text-[#D92B2B]'
                    : 'text-white/90 hover:text-white'
                }`}
              >
                {link.label}
                {isActive && solid && (
                  <motion.span
                    layoutId="navActive"
                    transition={{ type: 'spring', stiffness: 400, damping: 34 }}
                    className="absolute left-0 right-0 -bottom-1 h-[1.5px] bg-[#D92B2B]"
                  />
                )}
              </a>
            );
          })}
        </nav>

        {/* Actions */}
        <div className="flex items-center gap-2.5">
          <a
            href={`https://wa.me/${STUDIO_INFO.whatsappNumber}`}
            target="_blank"
            rel="noopener noreferrer"
            className="hidden sm:inline-flex items-center gap-2 px-4 py-2 rounded-full bg-[#16697A] hover:bg-[#125563] text-white text-xs font-medium tracking-wide transition-colors"
          >
            <MessageCircle className="w-3.5 h-3.5" />
            <span className="hidden xl:inline">{STUDIO_INFO.whatsappDisplay}</span>
            <span className="xl:hidden">WhatsApp</span>
          </a>

          {installPrompt && (
            <button
              type="button"
              onClick={handleInstall}
              aria-label="Installer l’application"
              className={`inline-flex items-center gap-2 p-2.5 sm:px-4 sm:py-2 rounded-full border text-xs font-medium tracking-wide transition-colors ${
                solid
                  ? 'border-[#141210]/15 dark:border-[#FAF7F2]/20 text-[#141210] dark:text-[#FAF7F2] hover:border-[#D92B2B]'
                  : 'border-white/25 text-white hover:border-white'
              }`}
            >
              <Download className="w-4 h-4 sm:w-3.5 sm:h-3.5" />
              <span className="hidden sm:inline">Installer l’app</span>
            </button>
          )}

          <button
            type="button"
            onClick={toggleTheme}
            aria-label="Changer de thème"
            className={`p-2.5 rounded-full border transition-colors ${
              solid
                ? 'border-[#141210]/15 dark:border-[#FAF7F2]/20 text-[#141210] dark:text-[#FAF7F2] hover:border-[#D92B2B]'
                : 'border-white/25 text-white hover:border-white'
            }`}
          >
            {isDark ? <Sun className="w-4 h-4" /> : <Moon className="w-4 h-4" />}
          </button>

          <button
            type="button"
            onClick={() => setMobileOpen((prev) => !prev)}
            aria-expanded={mobileOpen}
            aria-controls="mobile-menu"
            aria-label={mobileOpen ? 'Fermer le menu' : 'Ouvrir le menu'}
            className={`lg:hidden p-2.5 rounded-full border transition-colors ${
              solid
                ? 'border-[#141210]/15 dark:border-[#FAF7F2]/20 text-[#141210] dark:text-[#FAF7F2]'
                : 'border-white/25 text-white'
            }`}
          >
            {mobileOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
          </button>
        </div>
      </div>

      {/* Barre de progression de lecture */}
      <motion.div
        style={{ scaleX: progress }}
        className="absolute left-0 right-0 bottom-0 h-[2px] bg-[#D92B2B] origin-left"
        aria-hidden="true"
      />

      {/* Fluid Mobile Drawer */}
      <AnimatePresence>
        {mobileOpen && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            transition={{ duration: 0.35, ease: [0.22, 1, 0.36, 1] }}
            id="mobile-menu"
            className="lg:hidden overflow-hidden bg-[#FAF7F2] dark:bg-[#0E0D0C] border-b border-[#141210]/10 dark:border-[#FAF7F2]/10"
          >
            <nav className="px-6 py-6 flex flex-col space-y-4">
              {NAV_LINKS.map((link, i) => (
                <motion.a
                  key={link.href}
                  href={link.href}
                  initial={{ x: -16, opacity: 0 }}
                  animate={{ x: 0, opacity: 1 }}
                  transition={{ delay: i * 0.05 }}
                  onClick={() => setMobileOpen(false)}
                  className="font-serif text-2xl text-[#141210] dark:text-[#FAF7F2] hover:text-[#D92B2B] transition-colors"
                >
                  {link.label}
                </motion.a>
              ))}
              <a
                href={`https://wa.me/${STUDIO_INFO.whatsappNumber}`}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center justify-center gap-2 py-3 px-4 rounded-full bg-[#16697A] text-white text-xs uppercase tracking-[0.16em] font-semibold mt-2"
              >
                <MessageCircle className="w-4 h-4" />
                WhatsApp {STUDIO_INFO.whatsappDisplay}
              </a>
            </nav>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  );
}
