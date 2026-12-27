import { useRef } from 'react';
import { motion, useScroll, useTransform } from 'framer-motion';
import { STUDIO_INFO } from '../data/plans';

export default function About() {
  const sectionRef = useRef(null);
  const { scrollYProgress } = useScroll({
    target: sectionRef,
    offset: ['start end', 'end start'],
  });

  const imgY = useTransform(scrollYProgress, [0, 1], [-24, 24]);

  return (
    <section id="apropos" ref={sectionRef} className="scroll-mt-16 py-24 sm:py-32 px-5 sm:px-8 max-w-7xl mx-auto">
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-16 items-center">
        {/* Editorial Portrait with Parallax */}
        <div className="lg:col-span-5">
          <motion.div
            initial={{ opacity: 0, clipPath: 'inset(12% 0% 12% 0%)' }}
            whileInView={{ opacity: 1, clipPath: 'inset(0% 0% 0% 0%)' }}
            viewport={{ once: true, amount: 0.2 }}
            transition={{ duration: 0.9, ease: [0.22, 1, 0.36, 1] }}
            className="relative max-w-md mx-auto rounded-2xl overflow-hidden shadow-2xl border border-[#141210]/10 dark:border-[#FAF7F2]/10"
          >
            <motion.img
              style={{ y: imgY }}
              src="/images/WhatsApp%20Image%202026-11-30%20at%2007.05.15.jpeg"
              alt={STUDIO_INFO.photographer}
              loading="lazy"
              className="w-full h-[460px] object-cover object-top scale-105"
            />
          </motion.div>
        </div>

        {/* Bio & Editorial Composition */}
        <motion.div
          initial={{ opacity: 0, y: 24 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.2 }}
          transition={{ duration: 0.75, ease: [0.22, 1, 0.36, 1] }}
          className="lg:col-span-7"
        >
          <span className="font-mono text-xs uppercase tracking-[0.28em] text-[#D92B2B] font-medium block mb-3">
            À propos — Derrière l’objectif
          </span>
          <h2 className="font-serif text-4xl sm:text-5xl font-normal text-[#141210] dark:text-[#FAF7F2] leading-[1.1] mb-6">
            {STUDIO_INFO.photographer}, <br />
            <span className="italic font-light text-[#16697A] dark:text-[#E09F3E]">
              l’art du portrait sincère.
            </span>
          </h2>

          <div className="space-y-4 text-sm sm:text-base text-[#5C554E] dark:text-neutral-300 font-light leading-relaxed max-w-2xl">
            <p>
              Fondatrice de <strong className="text-[#141210] dark:text-white font-medium">Araine Photography</strong> et du studio{' '}
              <strong className="text-[#141210] dark:text-white font-medium">KidSmiles Photography</strong>, j’accompagne les familles entre{' '}
              <strong className="text-[#141210] dark:text-white font-medium">Dakar</strong> et <strong className="text-[#141210] dark:text-white font-medium">Paris</strong> pour figer les chapitres les plus précieux de la vie.
            </p>
            <p>
              De la fragilité des premiers jours de naissance aux éclats de rire des enfants, jusqu’aux portraits de famille, de grossesse et de couple, chaque séance est dirigée avec douceur, patience et exigence esthétique.
            </p>
          </div>

          <div className="mt-10 grid grid-cols-3 gap-6 pt-8 border-t border-[#141210]/10 dark:border-[#FAF7F2]/10 max-w-lg">
            <div>
              <p className="font-serif text-3xl text-[#D92B2B]">0–3m</p>
              <p className="font-mono text-[10px] uppercase tracking-[0.18em] text-[#5C554E] dark:text-neutral-400 mt-1">
                Naissance
              </p>
            </div>
            <div>
              <p className="font-serif text-3xl text-[#16697A] dark:text-[#E09F3E]">Kids</p>
              <p className="font-mono text-[10px] uppercase tracking-[0.18em] text-[#5C554E] dark:text-neutral-400 mt-1">
                Sourires Vrais
              </p>
            </div>
            <div>
              <p className="font-serif text-3xl text-[#141210] dark:text-[#FAF7F2]">Studio</p>
              <p className="font-mono text-[10px] uppercase tracking-[0.18em] text-[#5C554E] dark:text-neutral-400 mt-1">
                Couleur &amp; N&amp;B
              </p>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
