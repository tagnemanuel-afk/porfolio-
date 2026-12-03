import { useState, useMemo } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { CATEGORIES, PHOTOS } from '../data/photos';

const MAX_PER_TAB = 12;

export default function Gallery({ onSelectPhoto, onHoverImage }) {
  const [activeCategory, setActiveCategory] = useState('Sélection');
  const [expanded, setExpanded] = useState(false);

  const categoryPhotos = useMemo(() => {
    if (activeCategory === 'Sélection') {
      return PHOTOS.filter((p) => p.featured);
    }
    return PHOTOS.filter((p) => p.tags.includes(activeCategory));
  }, [activeCategory]);

  const displayedPhotos = expanded ? categoryPhotos : categoryPhotos.slice(0, MAX_PER_TAB);
  const hasMore = categoryPhotos.length > MAX_PER_TAB;

  const handleCategoryChange = (catId) => {
    setActiveCategory(catId);
    setExpanded(false);
  };

  // Asymmetrical editorial grid column spans on desktop
  const getSpanClass = (span, idx) => {
    if (span === 'wide') return 'lg:col-span-6 aspect-[4/3]';
    if (span === 'tall') return 'lg:col-span-4 aspect-[3/4]';
    return idx % 3 === 0 ? 'lg:col-span-5 aspect-[4/5]' : 'lg:col-span-3 aspect-[3/4]';
  };

  return (
    <section id="galerie" className="py-24 sm:py-32 px-5 sm:px-8 max-w-7xl mx-auto">
      {/* Editorial Section Header */}
      <motion.div
        initial={{ opacity: 0, y: 24 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true, amount: 0.2 }}
        transition={{ duration: 0.7, ease: [0.22, 1, 0.36, 1] }}
        className="flex flex-col lg:flex-row lg:items-end justify-between gap-6 mb-12"
      >
        <div>
          <span className="font-mono text-xs uppercase tracking-[0.28em] text-[#D92B2B] font-medium block mb-3">
            Portfolio Classifié
          </span>
          <h2 className="font-serif text-4xl sm:text-6xl font-normal tracking-tight text-[#141210] dark:text-[#FAF7F2]">
            Nos Meilleures <span className="italic font-light text-[#16697A] dark:text-[#E09F3E]">Images</span>
          </h2>
        </div>
        <p className="text-sm sm:text-base text-[#5C554E] dark:text-neutral-400 max-w-md font-light leading-relaxed">
          Une sélection d’excellence mise en avant dès l’ouverture, et classée par univers pour explorer chaque spécialité du studio.
        </p>
      </motion.div>

      {/* Animated Category Filter Pills */}
      <div
        className="flex flex-wrap items-center gap-2 sm:gap-2.5 mb-12 pb-4 border-b border-[#141210]/10 dark:border-[#FAF7F2]/10"
        role="tablist"
        aria-label="Filtrer par univers photographique"
      >
        {CATEGORIES.map((cat) => {
          const isActive = activeCategory === cat.id;
          const count =
            cat.id === 'Sélection'
              ? PHOTOS.filter((p) => p.featured).length
              : PHOTOS.filter((p) => p.tags.includes(cat.id)).length;

          return (
            <button
              key={cat.id}
              type="button"
              role="tab"
              aria-selected={isActive}
              onClick={() => handleCategoryChange(cat.id)}
              className={`relative px-4 py-2 rounded-full text-xs uppercase tracking-[0.14em] transition-colors flex items-center gap-2 ${
                isActive
                  ? 'text-white font-semibold'
                  : 'text-[#5C554E] dark:text-neutral-300 hover:text-[#141210] dark:hover:text-white font-medium'
              }`}
            >
              {isActive && (
                <motion.span
                  layoutId="activeCategoryPill"
                  transition={{ type: 'spring', stiffness: 380, damping: 32 }}
                  className="absolute inset-0 rounded-full bg-[#141210] dark:bg-[#D92B2B] -z-10"
                />
              )}
              <span>{cat.label}</span>
              <span className="font-mono text-[10px] opacity-70">{count}</span>
            </button>
          );
        })}
      </div>

      {/* Asymmetrical Editorial Gallery Grid */}
      <AnimatePresence mode="wait">
        <motion.div
          key={activeCategory + (expanded ? '-all' : '-top')}
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -12 }}
          transition={{ duration: 0.4, ease: [0.22, 1, 0.36, 1] }}
          className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-12 gap-5 sm:gap-6 items-stretch"
        >
          {displayedPhotos.map((photo, idx) => (
            <motion.article
              key={photo.id}
              initial={{ opacity: 0, y: 24, clipPath: 'inset(6% 0% 6% 0%)' }}
              whileInView={{ opacity: 1, y: 0, clipPath: 'inset(0% 0% 0% 0%)' }}
              viewport={{ once: true, amount: 0.1 }}
              transition={{
                duration: 0.6,
                delay: Math.min(idx * 0.05, 0.35),
                ease: [0.22, 1, 0.36, 1],
              }}
              onClick={() => onSelectPhoto(photo, categoryPhotos)}
              onMouseEnter={() => onHoverImage?.('VOIR ↗')}
              onMouseLeave={() => onHoverImage?.('')}
              className={`group relative overflow-hidden rounded-xl bg-[#F1ECE3] dark:bg-[#181614] cursor-pointer ${getSpanClass(
                photo.span,
                idx
              )}`}
            >
              <img
                src={photo.src}
                alt={photo.title}
                loading="lazy"
                className="w-full h-full object-cover transition-transform duration-700 ease-[cubic-bezier(0.22,1,0.36,1)] group-hover:scale-[1.03]"
              />

              {/* Subtle Hover Overlay (only appears on hover, no permanent clutter under image) */}
              <div className="absolute inset-0 bg-gradient-to-t from-black/75 via-black/15 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex flex-col justify-end p-5 text-white">
                <span className="font-mono text-[10px] uppercase tracking-[0.22em] text-[#E09F3E] mb-1">
                  {photo.category}
                </span>
                <h3 className="font-serif text-xl font-normal">{photo.title}</h3>
              </div>
            </motion.article>
          ))}
        </motion.div>
      </AnimatePresence>

      {/* Expand / Collapse button when a category has > 12 photos */}
      {hasMore && (
        <div className="mt-12 text-center">
          <button
            type="button"
            onClick={() => setExpanded((prev) => !prev)}
            className="px-7 py-3.5 rounded-full border border-[#141210]/20 dark:border-[#FAF7F2]/20 hover:border-[#D92B2B] text-xs uppercase tracking-[0.18em] font-semibold text-[#141210] dark:text-[#FAF7F2] hover:text-[#D92B2B] transition-colors"
          >
            {expanded
              ? 'Réduire la série'
              : `Voir toute la série (${categoryPhotos.length} photos)`}
          </button>
        </div>
      )}
    </section>
  );
}
