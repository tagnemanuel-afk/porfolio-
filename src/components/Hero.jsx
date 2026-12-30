import { useRef } from 'react';
import { motion, useScroll, useTransform, useMotionValue, useSpring } from 'framer-motion';
import { ArrowDownRight } from 'lucide-react';
import MagneticButton from './MagneticButton';

export default function Hero() {
  const containerRef = useRef(null);
  const { scrollYProgress } = useScroll({
    target: containerRef,
    offset: ['start start', 'end start'],
  });

  const bgY = useTransform(scrollYProgress, [0, 1], ['0%', '18%']);
  const textY = useTransform(scrollYProgress, [0, 1], ['0%', '24%']);

  // Subtle mouse-following parallax for editorial floating portrait
  const mouseX = useMotionValue(0);
  const mouseY = useMotionValue(0);
  const cardX = useSpring(mouseX, { stiffness: 120, damping: 25 });
  const cardY = useSpring(mouseY, { stiffness: 120, damping: 25 });

  const handleMouseMove = (e) => {
    const { innerWidth, innerHeight } = window;
    mouseX.set(((e.clientX / innerWidth) - 0.5) * 18);
    mouseY.set(((e.clientY / innerHeight) - 0.5) * 18);
  };

  return (
    <section
      id="accueil"
      ref={containerRef}
      onMouseMove={handleMouseMove}
      className="relative min-h-screen flex items-end pb-16 sm:pb-24 pt-28 overflow-hidden bg-[#141210] text-[#FAF7F2]"
    >
      {/* Full-screen Parallax Background Photography */}
      <motion.div style={{ y: bgY }} className="absolute inset-0 z-0">
        <motion.img
          initial={{ scale: 1.12, clipPath: 'inset(8% 0% 8% 0%)' }}
          animate={{ scale: 1.03, clipPath: 'inset(0% 0% 0% 0%)' }}
          transition={{ duration: 1.3, ease: [0.22, 1, 0.36, 1] }}
          src="/images/WhatsApp%20Image%202026-11-30%20at%2007.05.14.jpeg"
          fetchPriority="high"
          alt="Ariane Photography — Portrait d'Art & Parures Traditionnelles"
          className="w-full h-full object-cover object-center brightness-[0.45] contrast-[1.06]"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-[#141210] via-[#141210]/45 to-black/50" />
      </motion.div>

      {/* Main Editorial Content */}
      <motion.div
        style={{ y: textY }}
        className="relative z-10 max-w-7xl mx-auto px-5 sm:px-8 w-full grid grid-cols-1 lg:grid-cols-12 gap-10 items-end"
      >
        <div className="lg:col-span-8">
          <div className="overflow-hidden mb-4">
            <motion.p
              initial={{ y: '100%' }}
              animate={{ y: '0%' }}
              transition={{ duration: 0.7, delay: 0.25, ease: [0.22, 1, 0.36, 1] }}
              className="font-mono text-xs uppercase tracking-[0.32em] text-[#E09F3E]"
            >
              Ariane Photography · Mulhouse et alentours
            </motion.p>
          </div>

          <h1 className="font-serif text-5xl sm:text-7xl lg:text-[5.25rem] font-normal leading-[0.98] tracking-tight mb-6">
            <span className="block overflow-hidden">
              <motion.span
                initial={{ y: '100%' }}
                animate={{ y: '0%' }}
                transition={{ duration: 0.8, delay: 0.35, ease: [0.22, 1, 0.36, 1] }}
                className="block"
              >
                Capturer la joie,
              </motion.span>
            </span>
            <span className="block overflow-hidden">
              <motion.span
                initial={{ y: '100%' }}
                animate={{ y: '0%' }}
                transition={{ duration: 0.8, delay: 0.48, ease: [0.22, 1, 0.36, 1] }}
                className="block italic font-light text-[#FAF7F2]/90"
              >
                révéler <span className="text-[#D92B2B] not-italic font-normal">l’émotion.</span>
              </motion.span>
            </span>
          </h1>

          <motion.p
            initial={{ opacity: 0, y: 16 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, delay: 0.65 }}
            className="text-sm sm:text-base text-[#FAF7F2]/80 max-w-xl font-light leading-relaxed mb-8"
          >
            Portraits d’enfants lumineux, douceur des premiers jours de naissance, grossesses, couples et souvenirs de famille en studio et en lumière naturelle.
          </motion.p>

          <motion.div
            initial={{ opacity: 0, y: 16 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, delay: 0.78 }}
            className="flex flex-wrap items-center gap-4"
          >
            <MagneticButton
              onClick={() => document.getElementById('galerie')?.scrollIntoView({ behavior: 'smooth' })}
              className="inline-flex items-center gap-2.5 px-7 py-4 rounded-full bg-[#D92B2B] hover:bg-[#b92222] text-white text-xs uppercase tracking-[0.2em] font-semibold transition-colors shadow-xl"
            >
              <span>Explorer la sélection</span>
              <ArrowDownRight className="w-4 h-4" />
            </MagneticButton>

            <MagneticButton
              onClick={() => document.getElementById('plans')?.scrollIntoView({ behavior: 'smooth' })}
              className="inline-flex items-center gap-2 px-7 py-4 rounded-full border border-white/30 hover:border-[#E09F3E] text-white hover:text-[#E09F3E] text-xs uppercase tracking-[0.2em] font-medium transition-colors"
            >
              <span>Voir les plans &amp; tarifs</span>
            </MagneticButton>
          </motion.div>
        </div>

        {/* Floating Editorial Portrait Accent (Desktop) */}
        <motion.div
          style={{ x: cardX, y: cardY }}
          initial={{ opacity: 0, clipPath: 'inset(100% 0% 0% 0%)' }}
          animate={{ opacity: 1, clipPath: 'inset(0% 0% 0% 0%)' }}
          transition={{ duration: 1, delay: 0.55, ease: [0.22, 1, 0.36, 1] }}
          className="hidden lg:block lg:col-span-4 justify-self-end"
        >
          <div className="w-64 xl:w-72 aspect-[3/4] rounded-2xl overflow-hidden border-2 border-[#E09F3E]/50 shadow-2xl">
            <img
              src="/images/WhatsApp%20Image%202026-12-01%20at%2006.56.27%20(9).jpeg"
              alt="Rayon de Soleil & Wax — KidSmiles Studio"
              className="w-full h-full object-cover"
            />
          </div>
        </motion.div>
      </motion.div>

      {/* Indicateur de défilement */}
      <motion.a
        href="#galerie"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1.4, duration: 0.6 }}
        aria-label="Faire défiler vers la galerie"
        className="hidden sm:flex absolute bottom-8 right-8 z-10 flex-col items-center gap-3 font-mono text-[10px] uppercase tracking-[0.3em] text-white/60 hover:text-white transition-colors [writing-mode:vertical-rl]"
      >
        Défiler
        <span className="relative block w-px h-14 bg-white/20 overflow-hidden">
          <motion.span
            className="absolute inset-x-0 top-0 h-1/2 bg-white"
            animate={{ y: ['-100%', '200%'] }}
            transition={{ duration: 1.8, repeat: Infinity, ease: 'easeInOut' }}
          />
        </span>
      </motion.a>
    </section>
  );
}
