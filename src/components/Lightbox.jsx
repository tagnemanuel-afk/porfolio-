import { useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { X, ChevronLeft, ChevronRight, Camera } from 'lucide-react';

export default function Lightbox({ photo, photos, onClose, onNavigate }) {
  const touchStartX = useRef(0);

  const currentIndex = photo ? photos.findIndex((p) => p.id === photo.id) : -1;

  useEffect(() => {
    if (!photo) return;
    document.body.classList.add('no-scroll');

    const handleKey = (e) => {
      if (e.key === 'Escape') onClose();
      if (e.key === 'ArrowRight' && currentIndex !== -1) {
        onNavigate(photos[(currentIndex + 1) % photos.length]);
      }
      if (e.key === 'ArrowLeft' && currentIndex !== -1) {
        onNavigate(photos[(currentIndex - 1 + photos.length) % photos.length]);
      }
    };

    window.addEventListener('keydown', handleKey);
    return () => {
      document.body.classList.remove('no-scroll');
      window.removeEventListener('keydown', handleKey);
    };
  }, [photo, currentIndex, photos, onClose, onNavigate]);

  const handleTouchStart = (e) => {
    touchStartX.current = e.changedTouches[0].screenX;
  };

  const handleTouchEnd = (e) => {
    if (!photo || currentIndex === -1) return;
    const diff = e.changedTouches[0].screenX - touchStartX.current;
    if (Math.abs(diff) > 45) {
      if (diff < 0) {
        onNavigate(photos[(currentIndex + 1) % photos.length]);
      } else {
        onNavigate(photos[(currentIndex - 1 + photos.length) % photos.length]);
      }
    }
  };

  return (
    <AnimatePresence>
      {photo && (
        <motion.div
          key="lightbox-backdrop"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          transition={{ duration: 0.25 }}
          onClick={onClose}
          onTouchStart={handleTouchStart}
          onTouchEnd={handleTouchEnd}
          className="fixed inset-0 z-50 flex items-center justify-center bg-[#0E0D0C]/95 backdrop-blur-xl p-4 sm:p-8"
          role="dialog"
          aria-modal="true"
          aria-label={photo.title}
        >
          {/* Close Button */}
          <button
            type="button"
            onClick={onClose}
            aria-label="Fermer la visionneuse"
            className="absolute top-4 right-4 sm:top-6 sm:right-6 z-20 p-3 rounded-full bg-white/10 hover:bg-[#D92B2B] text-white transition-colors"
          >
            <X className="w-5 h-5" />
          </button>

          {/* Prev Button */}
          <button
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              onNavigate(photos[(currentIndex - 1 + photos.length) % photos.length]);
            }}
            aria-label="Photo précédente"
            className="absolute left-3 sm:left-6 top-1/2 -translate-y-1/2 z-20 p-3 rounded-full bg-white/10 hover:bg-[#D92B2B] text-white transition-colors"
          >
            <ChevronLeft className="w-6 h-6" />
          </button>

          {/* Image & EXIF Content */}
          <motion.div
            key={photo.id}
            initial={{ opacity: 0, scale: 0.96, y: 10 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.96, y: -10 }}
            transition={{ duration: 0.3, ease: [0.22, 1, 0.36, 1] }}
            onClick={(e) => e.stopPropagation()}
            className="max-w-5xl w-full flex flex-col items-center text-center"
          >
            <img
              src={photo.src}
              alt={photo.title}
              className="max-h-[70vh] w-auto max-w-full rounded-xl object-contain shadow-2xl select-none"
            />

            <div className="mt-5 text-white max-w-xl px-4">
              <div className="flex items-center justify-center gap-2 font-mono text-[11px] uppercase tracking-[0.22em] text-[#E09F3E] mb-1">
                <span>{photo.category}</span>
                <span className="text-white/40">·</span>
                <span className="text-white/70">
                  {currentIndex + 1} / {photos.length}
                </span>
              </div>
              <h3 className="font-serif text-2xl sm:text-3xl font-normal">{photo.title}</h3>
              <p className="text-xs sm:text-sm text-white/75 font-light mt-1">{photo.desc}</p>

              <div className="mt-3 inline-flex flex-wrap items-center justify-center gap-2.5 px-4 py-1.5 rounded-full bg-white/5 border border-white/10 font-mono text-[11px] text-white/80">
                <Camera className="w-3.5 h-3.5 text-[#E09F3E]" />
                <span>{photo.camera}</span>
                <span className="text-white/30">|</span>
                <span>{photo.lens}</span>
                <span className="text-white/30">|</span>
                <span className="text-[#E09F3E]">
                  {photo.aperture} · {photo.shutter} · ISO {photo.iso}
                </span>
              </div>
            </div>
          </motion.div>

          {/* Next Button */}
          <button
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              onNavigate(photos[(currentIndex + 1) % photos.length]);
            }}
            aria-label="Photo suivante"
            className="absolute right-3 sm:right-6 top-1/2 -translate-y-1/2 z-20 p-3 rounded-full bg-white/10 hover:bg-[#D92B2B] text-white transition-colors"
          >
            <ChevronRight className="w-6 h-6" />
          </button>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
