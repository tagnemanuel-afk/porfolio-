import { useCallback, useEffect, useRef, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { X, ChevronLeft, ChevronRight, Camera, Info } from 'lucide-react';

const EASE = [0.22, 1, 0.36, 1];

export default function Lightbox({ photo, photos, onClose, onNavigate }) {
  const [direction, setDirection] = useState(0);
  const [showInfo, setShowInfo] = useState(true);
  const closeRef = useRef(null);
  const stripRef = useRef(null);
  const lastFocused = useRef(null);

  const currentIndex = photo ? photos.findIndex((p) => p.id === photo.id) : -1;
  const total = photos.length;

  const go = useCallback(
    (step) => {
      if (currentIndex === -1 || total < 2) return;
      setDirection(step);
      onNavigate(photos[(currentIndex + step + total) % total]);
    },
    [currentIndex, total, photos, onNavigate]
  );

  // Verrouillage du scroll, clavier, restauration du focus
  useEffect(() => {
    if (!photo) return undefined;
    lastFocused.current = document.activeElement;
    document.body.classList.add('no-scroll');
    closeRef.current?.focus({ preventScroll: true });

    return () => {
      document.body.classList.remove('no-scroll');
      lastFocused.current?.focus?.({ preventScroll: true });
    };
    // Exécuté à l'ouverture / fermeture seulement
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [Boolean(photo)]);

  useEffect(() => {
    if (!photo) return undefined;
    const handleKey = (e) => {
      if (e.key === 'Escape') onClose();
      if (e.key === 'ArrowRight') go(1);
      if (e.key === 'ArrowLeft') go(-1);
      if (e.key.toLowerCase() === 'i') setShowInfo((v) => !v);
    };
    window.addEventListener('keydown', handleKey);
    return () => window.removeEventListener('keydown', handleKey);
  }, [photo, go, onClose]);

  // Précharge les images voisines + centre la miniature active
  useEffect(() => {
    if (currentIndex === -1) return;
    [1, -1].forEach((step) => {
      const next = photos[(currentIndex + step + total) % total];
      if (next) new Image().src = next.src;
    });
    const thumb = stripRef.current?.querySelector(`[data-index="${currentIndex}"]`);
    thumb?.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
  }, [currentIndex, photos, total]);

  const handleDragEnd = (_, info) => {
    if (info.offset.x < -60 || info.velocity.x < -400) go(1);
    else if (info.offset.x > 60 || info.velocity.x > 400) go(-1);
  };

  return (
    <AnimatePresence>
      {photo && (
        <motion.div
          key="lightbox"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          transition={{ duration: 0.25 }}
          className="fixed inset-0 z-[60] flex flex-col bg-[#0E0D0C]/97 backdrop-blur-xl text-white"
          role="dialog"
          aria-modal="true"
          aria-label={`Visionneuse : ${photo.title}`}
        >
          {/* Barre supérieure */}
          <div className="relative z-20 flex items-center justify-between px-4 sm:px-6 py-4">
            <p className="font-mono text-[11px] uppercase tracking-[0.22em] text-white/70">
              <span className="text-white">{String(currentIndex + 1).padStart(2, '0')}</span>
              <span className="mx-1.5 text-white/30">/</span>
              {String(total).padStart(2, '0')}
            </p>
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={() => setShowInfo((v) => !v)}
                aria-pressed={showInfo}
                aria-label="Afficher les informations de la photo"
                className={`p-2.5 rounded-full transition-colors ${showInfo ? 'bg-white/15' : 'bg-white/5'} hover:bg-white/25`}
              >
                <Info className="w-4 h-4" />
              </button>
              <button
                ref={closeRef}
                type="button"
                onClick={onClose}
                aria-label="Fermer la visionneuse"
                className="p-2.5 rounded-full bg-white/10 hover:bg-[#D92B2B] transition-colors"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
          </div>

          {/* Scène principale : clic sur le fond = fermer */}
          <div className="relative flex-1 min-h-0 flex items-center justify-center px-4 sm:px-20" onClick={onClose}>
            <button
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                go(-1);
              }}
              aria-label="Photo précédente"
              className="hidden sm:flex absolute left-5 top-1/2 -translate-y-1/2 z-20 w-12 h-12 items-center justify-center rounded-full border border-white/15 hover:bg-white hover:text-[#141210] transition-colors"
            >
              <ChevronLeft className="w-5 h-5" />
            </button>

            <AnimatePresence initial={false} custom={direction} mode="popLayout">
              <motion.img
                key={photo.id}
                src={photo.src}
                alt={photo.title}
                width={photo.width}
                height={photo.height}
                custom={direction}
                variants={{
                  enter: (d) => ({ opacity: 0, x: d * 60, scale: 0.98 }),
                  center: { opacity: 1, x: 0, scale: 1 },
                  exit: (d) => ({ opacity: 0, x: d * -60, scale: 0.98 }),
                }}
                initial="enter"
                animate="center"
                exit="exit"
                transition={{ duration: 0.45, ease: EASE }}
                drag={total > 1 ? 'x' : false}
                dragConstraints={{ left: 0, right: 0 }}
                dragElastic={0.6}
                onDragEnd={handleDragEnd}
                onClick={(e) => e.stopPropagation()}
                draggable={false}
                className="max-h-full max-w-full w-auto h-auto object-contain rounded-md shadow-2xl select-none cursor-grab active:cursor-grabbing touch-pan-y"
              />
            </AnimatePresence>

            <button
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                go(1);
              }}
              aria-label="Photo suivante"
              className="hidden sm:flex absolute right-5 top-1/2 -translate-y-1/2 z-20 w-12 h-12 items-center justify-center rounded-full border border-white/15 hover:bg-white hover:text-[#141210] transition-colors"
            >
              <ChevronRight className="w-5 h-5" />
            </button>
          </div>

          {/* Légende + EXIF */}
          <AnimatePresence initial={false}>
            {showInfo && (
              <motion.div
                key={`info-${photo.id}`}
                initial={{ opacity: 0, y: 8 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: 8 }}
                transition={{ duration: 0.3, ease: EASE }}
                className="relative z-10 text-center px-5 pt-4"
              >
                <p className="font-mono text-[10px] uppercase tracking-[0.24em] text-[#E09F3E] mb-1">{photo.category}</p>
                <h3 className="font-serif text-2xl sm:text-3xl font-normal leading-tight">{photo.title}</h3>
                <p className="text-xs sm:text-sm text-white/70 font-light mt-1 max-w-xl mx-auto">{photo.desc}</p>
                <div className="mt-3 hidden sm:inline-flex flex-wrap items-center justify-center gap-2.5 px-4 py-1.5 rounded-full bg-white/5 border border-white/10 font-mono text-[11px] text-white/75">
                  <Camera className="w-3.5 h-3.5 text-[#E09F3E]" />
                  <span>{photo.camera}</span>
                  <span className="text-white/30">|</span>
                  <span>{photo.lens}</span>
                  <span className="text-white/30">|</span>
                  <span className="text-[#E09F3E]">
                    {photo.aperture} · {photo.shutter} · ISO {photo.iso}
                  </span>
                </div>
              </motion.div>
            )}
          </AnimatePresence>

          {/* Pellicule de miniatures */}
          <div
            ref={stripRef}
            className="relative z-10 flex gap-2 overflow-x-auto px-4 sm:px-6 py-4 [scrollbar-width:none] [&::-webkit-scrollbar]:hidden"
            aria-label="Miniatures"
          >
            {photos.map((p, i) => {
              const active = i === currentIndex;
              return (
                <button
                  key={p.id}
                  type="button"
                  data-index={i}
                  onClick={() => {
                    setDirection(i > currentIndex ? 1 : -1);
                    onNavigate(p);
                  }}
                  aria-label={`Voir ${p.title}`}
                  aria-current={active ? 'true' : undefined}
                  className={`relative shrink-0 h-14 sm:h-16 aspect-[3/4] rounded overflow-hidden transition-all duration-300 ${
                    active ? 'opacity-100 ring-2 ring-[#E09F3E] ring-offset-2 ring-offset-[#0E0D0C]' : 'opacity-40 hover:opacity-80'
                  } ${i === 0 ? 'ml-auto' : ''} ${i === photos.length - 1 ? 'mr-auto' : ''}`}
                >
                  <img src={p.src} alt="" loading="lazy" className="w-full h-full object-cover" />
                </button>
              );
            })}
          </div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
