import { useEffect, useRef, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';

const EASE = [0.22, 1, 0.36, 1];

const STEPS = [
  {
    title: 'Réservation',
    text: 'Choisissez une formule, puis fixons ensemble la date par WhatsApp ou email. Séances à Mulhouse et alentours, sur réservation en semaine et disponibles le week-end. Déplacement possible.',
    image: '/images/WhatsApp%20Image%202026-12-01%20at%2006.56.27%20(3).jpeg',
    alt: 'Enfant formant un cœur avec ses mains',
  },
  {
    title: 'Préparation',
    text: 'Conseils de tenues et d’ambiances avant le jour J. Langes, accessoires et décors du studio sont inclus : vous venez simplement comme vous êtes.',
    image: '/images/WhatsApp%20Image%202026-12-01%20at%2006.56.27%20(2).jpeg',
    alt: 'Petite fille en robe de dentelle et couronne de fleurs',
  },
  {
    title: 'La séance',
    text: 'Au rythme de chacun, sans précipitation. Une approche ludique et patiente pour des sourires vrais, jamais forcés.',
    image: '/images/WhatsApp%20Image%202026-11-30%20at%2007.05.14%20(8).jpeg',
    alt: 'Enfant éclatant de rire en studio',
  },
  {
    title: 'Sélection & retouche',
    text: 'Vous choisissez vos images préférées. Elles sont ensuite retouchées une à une, en couleur et en noir & blanc, et livrées en HD.',
    image: '/images/WhatsApp%20Image%202026-11-30%20at%2007.05.14%20(4).jpeg',
    alt: 'Couple enlacé, alliance en noir et blanc',
  },
];

function Step({ step, index, isActive, onActive }) {
  const ref = useRef(null);

  useEffect(() => {
    const node = ref.current;
    if (!node) return undefined;
    const observer = new IntersectionObserver(
      ([entry]) => entry.isIntersecting && onActive(index),
      { rootMargin: '-45% 0px -45% 0px' }
    );
    observer.observe(node);
    return () => observer.disconnect();
  }, [index, onActive]);

  return (
    <li
      ref={ref}
      className={`py-10 lg:py-0 lg:min-h-[60vh] lg:flex lg:flex-col lg:justify-center border-t border-[#141210]/10 dark:border-[#FAF7F2]/10 lg:border-0 transition-opacity duration-500 ${
        isActive ? 'lg:opacity-100' : 'lg:opacity-30'
      }`}
    >
      {/* Image visible sur mobile / tablette uniquement */}
      <img
        src={step.image}
        alt={step.alt}
        loading="lazy"
        className="lg:hidden w-full aspect-[4/3] object-cover rounded-lg mb-6"
      />
      <span className="font-mono text-xs tracking-[0.24em] text-[#D92B2B]">
        {String(index + 1).padStart(2, '0')} / {String(STEPS.length).padStart(2, '0')}
      </span>
      <h3 className="font-serif text-3xl sm:text-5xl font-normal mt-3 mb-4 text-[#141210] dark:text-[#FAF7F2]">
        {step.title}
      </h3>
      <p className="text-sm sm:text-base text-[#5C554E] dark:text-neutral-400 font-light leading-relaxed max-w-md">
        {step.text}
      </p>
    </li>
  );
}

export default function Process() {
  const [active, setActive] = useState(0);

  return (
    <section id="seance" className="scroll-mt-16 py-24 sm:py-32 px-5 sm:px-8 max-w-7xl mx-auto">
      <motion.div
        initial={{ opacity: 0, y: 24 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true, amount: 0.3 }}
        transition={{ duration: 0.7, ease: EASE }}
        className="max-w-2xl mb-8 lg:mb-0"
      >
        <span className="font-mono text-xs uppercase tracking-[0.28em] text-[#D92B2B] font-medium block mb-3">
          02 — Le déroulé
        </span>
        <h2 className="font-serif text-4xl sm:text-6xl font-normal tracking-tight text-[#141210] dark:text-[#FAF7F2]">
          Une séance, <span className="italic font-light text-[#16697A] dark:text-[#E09F3E]">en quatre temps</span>
        </h2>
      </motion.div>

      <div className="lg:grid lg:grid-cols-12 lg:gap-16">
        {/* Image collante qui change avec l'étape (grand écran) */}
        <div className="hidden lg:block lg:col-span-6">
          <div className="sticky top-24 h-[calc(100vh-8rem)] max-h-[720px] flex items-center">
            <div className="relative w-full aspect-[4/5] max-h-full rounded-xl overflow-hidden bg-[#F1ECE3] dark:bg-[#181614]">
              <AnimatePresence initial={false}>
                <motion.img
                  key={active}
                  src={STEPS[active].image}
                  alt={STEPS[active].alt}
                  initial={{ opacity: 0, scale: 1.08 }}
                  animate={{ opacity: 1, scale: 1 }}
                  exit={{ opacity: 0 }}
                  transition={{ duration: 0.8, ease: EASE }}
                  className="absolute inset-0 w-full h-full object-cover"
                />
              </AnimatePresence>
              <div className="absolute bottom-5 left-5 right-5 flex gap-1.5">
                {STEPS.map((s, i) => (
                  <span key={s.title} className="h-[3px] flex-1 rounded-full bg-white/30 overflow-hidden">
                    <motion.span
                      className="block h-full bg-white origin-left"
                      animate={{ scaleX: i <= active ? 1 : 0 }}
                      transition={{ duration: 0.5, ease: EASE }}
                    />
                  </span>
                ))}
              </div>
            </div>
          </div>
        </div>

        <ol className="lg:col-span-6 lg:py-[10vh]">
          {STEPS.map((step, i) => (
            <Step key={step.title} step={step} index={i} isActive={active === i} onActive={setActive} />
          ))}
        </ol>
      </div>
    </section>
  );
}
