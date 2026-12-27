import { useState, useMemo } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { ArrowUpRight } from 'lucide-react';
import { CATEGORIES, PHOTOS } from '../data/photos';

const MAX_PER_TAB = 12;
const EASE = [0.22, 1, 0.36, 1];

const countFor = (id) =>
  id === 'Sélection' ? PHOTOS.filter((p) => p.featured).length : PHOTOS.filter((p) => p.tags.includes(id)).length;

function PhotoCard({ photo, index, onOpen, onHoverImage }) {
  return (
    <motion.figure
      initial={{ opacity: 0, y: 32 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, amount: 0.15 }}
      transition={{ duration: 0.7, delay: (index % 3) * 0.08, ease: EASE }}
      className="mb-5 sm:mb-6 break-inside-avoid"
    >
      <button
        type="button"
        onClick={onOpen}
        onMouseEnter={() => onHoverImage?.('Voir')}
        onMouseLeave={() => onHoverImage?.('')}
        aria-label={`Agrandir : ${photo.title}`}
        className="group relative block w-full overflow-hidden rounded-lg bg-[#F1ECE3] dark:bg-[#181614] text-left cursor-pointer focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-[#D92B2B]"
      >
        <img
          src={photo.src}
          alt={photo.title}
          width={photo.width}
          height={photo.height}
          loading="lazy"
          decoding="async"
          className="block w-full h-auto transition-[transform,filter] duration-[900ms] ease-[cubic-bezier(0.22,1,0.36,1)] group-hover:scale-[1.04] group-hover:brightness-[0.82]"
        />

        <span className="absolute top-3 left-3 font-mono text-[10px] tracking-[0.2em] text-white/90 bg-black/30 backdrop-blur-sm rounded-full px-2.5 py-1 opacity-0 -translate-y-1 group-hover:opacity-100 group-hover:translate-y-0 transition-all duration-300">
          {String(index + 1).padStart(2, '0')}
        </span>

        <figcaption className="absolute inset-x-0 bottom-0 p-4 sm:p-5 text-white bg-gradient-to-t from-black/70 via-black/20 to-transparent translate-y-3 opacity-0 group-hover:translate-y-0 group-hover:opacity-100 group-focus-visible:translate-y-0 group-focus-visible:opacity-100 [@media(hover:none)]:translate-y-0 [@media(hover:none)]:opacity-100 transition-all duration-500 ease-[cubic-bezier(0.22,1,0.36,1)] flex items-end justify-between gap-3">
          <span>
            <span className="block font-mono text-[10px] uppercase tracking-[0.22em] text-[#E09F3E] mb-1">
              {photo.category}
            </span>
            <span className="block font-serif text-xl leading-tight">{photo.title}</span>
          </span>
          <span className="shrink-0 w-9 h-9 rounded-full bg-white text-[#141210] flex items-center justify-center">
            <ArrowUpRight className="w-4 h-4" />
          </span>
        </figcaption>
      </button>
    </motion.figure>
  );
}

export default function Gallery({ onSelectPhoto, onHoverImage }) {
  const [activeCategory, setActiveCategory] = useState('Sélection');
  const [expanded, setExpanded] = useState(false);

  const categoryPhotos = useMemo(() => {
    if (activeCategory === 'Sélection') return PHOTOS.filter((p) => p.featured);
    return PHOTOS.filter((p) => p.tags.includes(activeCategory));
  }, [activeCategory]);

  const displayedPhotos = expanded ? categoryPhotos : categoryPhotos.slice(0, MAX_PER_TAB);
  const hasMore = categoryPhotos.length > MAX_PER_TAB;

  const handleCategoryChange = (catId) => {
    setActiveCategory(catId);
    setExpanded(false);
  };

  return (
    <section id="galerie" className="py-24 sm:py-32 px-5 sm:px-8 max-w-7xl mx-auto scroll-mt-16">
      {/* En-tête éditorial */}
      <motion.div
        initial={{ opacity: 0, y: 24 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true, amount: 0.2 }}
        transition={{ duration: 0.7, ease: EASE }}
        className="flex flex-col lg:flex-row lg:items-end justify-between gap-6 mb-10 sm:mb-12"
      >
        <div>
          <span className="font-mono text-xs uppercase tracking-[0.28em] text-[#D92B2B] font-medium block mb-3">
            01 — Portfolio
          </span>
          <h2 className="font-serif text-4xl sm:text-6xl font-normal tracking-tight text-[#141210] dark:text-[#FAF7F2]">
            Nos meilleures <span className="italic font-light text-[#16697A] dark:text-[#E09F3E]">images</span>
          </h2>
        </div>
        <p className="text-sm sm:text-base text-[#5C554E] dark:text-neutral-400 max-w-md font-light leading-relaxed">
          Une sélection mise en avant dès l’ouverture, classée par univers pour explorer chaque spécialité du studio.
          Cliquez sur une image pour l’agrandir.
        </p>
      </motion.div>

      {/* Filtres : défilement horizontal sur mobile, retour à la ligne sur grand écran */}
      <div className="-mx-5 sm:mx-0 mb-10 sm:mb-12 border-b border-[#141210]/10 dark:border-[#FAF7F2]/10">
        <div
          className="flex sm:flex-wrap items-center gap-2 sm:gap-2.5 overflow-x-auto px-5 sm:px-0 pb-4 [scrollbar-width:none] [&::-webkit-scrollbar]:hidden"
          role="tablist"
          aria-label="Filtrer par univers photographique"
        >
          {CATEGORIES.map((cat) => {
            const isActive = activeCategory === cat.id;
            return (
              <button
                key={cat.id}
                type="button"
                role="tab"
                aria-selected={isActive}
                onClick={() => handleCategoryChange(cat.id)}
                className={`relative isolate shrink-0 px-4 py-2 rounded-full text-xs uppercase tracking-[0.14em] transition-colors flex items-center gap-2 border whitespace-nowrap ${
                  isActive
                    ? 'text-white font-semibold border-[#D92B2B]'
                    : 'border-[#141210]/15 dark:border-[#FAF7F2]/15 text-[#5C554E] dark:text-neutral-300 hover:border-[#D92B2B] hover:text-[#141210] dark:hover:text-white font-medium'
                }`}
              >
                {isActive && (
                  <motion.span
                    layoutId="activeCategoryPill"
                    transition={{ type: 'spring', stiffness: 380, damping: 32 }}
                    className="absolute inset-0 rounded-full bg-[#D92B2B] shadow-md shadow-[#D92B2B]/25 z-0"
                  />
                )}
                <span className="relative z-10">{cat.label}</span>
                <span className="relative z-10 font-mono text-[10px] opacity-80">{countFor(cat.id)}</span>
              </button>
            );
          })}
        </div>
      </div>

      {/* Maçonnerie : chaque photo garde son format d'origine, sans recadrage */}
      <AnimatePresence mode="wait">
        <motion.div
          key={activeCategory}
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0, transition: { duration: 0.2 } }}
          transition={{ duration: 0.35, ease: EASE }}
          className="columns-1 min-[520px]:columns-2 lg:columns-3 gap-5 sm:gap-6"
        >
          {displayedPhotos.map((photo, idx) => (
            <PhotoCard
              key={photo.id}
              photo={photo}
              index={idx}
              onHoverImage={onHoverImage}
              onOpen={() => onSelectPhoto(photo, categoryPhotos)}
            />
          ))}
        </motion.div>
      </AnimatePresence>

      {hasMore && (
        <div className="mt-10 text-center">
          <button
            type="button"
            onClick={() => setExpanded((prev) => !prev)}
            className="px-7 py-3.5 rounded-full border border-[#141210]/20 dark:border-[#FAF7F2]/20 hover:border-[#D92B2B] text-xs uppercase tracking-[0.18em] font-semibold text-[#141210] dark:text-[#FAF7F2] hover:text-[#D92B2B] transition-colors"
          >
            {expanded ? 'Réduire la série' : `Voir toute la série (${categoryPhotos.length} photos)`}
          </button>
        </div>
      )}
    </section>
  );
}
