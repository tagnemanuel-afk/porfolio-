import { motion } from 'framer-motion';
import { Check, ArrowUpRight } from 'lucide-react';
import { PLANS } from '../data/plans';

export default function Plans({ onSelectPlan }) {
  return (
    <section
      id="plans"
      className="scroll-mt-16 py-24 sm:py-32 px-5 sm:px-8 bg-[#F1ECE3]/75 dark:bg-[#181614]/60 border-y border-[#141210]/10 dark:border-[#FAF7F2]/10"
    >
      <div className="max-w-7xl mx-auto">
        <motion.div
          initial={{ opacity: 0, y: 24 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.2 }}
          transition={{ duration: 0.7, ease: [0.22, 1, 0.36, 1] }}
          className="text-center max-w-2xl mx-auto mb-16"
        >
          <span className="font-mono text-xs uppercase tracking-[0.28em] text-[#D92B2B] font-medium block mb-3">
            03 — Plans &amp; Tarifs
          </span>
          <h2 className="font-serif text-4xl sm:text-5xl font-normal text-[#141210] dark:text-[#FAF7F2] mb-4">
            Choisissez Votre <span className="italic font-light text-[#16697A] dark:text-[#E09F3E]">Séance</span>
          </h2>
          <p className="text-sm sm:text-base text-[#5C554E] dark:text-neutral-400 font-light">
            Des formules transparentes, pensées pour chaque étape de votre histoire. Sélectionnez un plan pour réserver en un clic.
          </p>
        </motion.div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {PLANS.map((plan, idx) => (
            <motion.div
              key={plan.id}
              initial={{ opacity: 0, y: 24 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, amount: 0.15 }}
              transition={{ duration: 0.6, delay: idx * 0.08, ease: [0.22, 1, 0.36, 1] }}
              whileHover={{ y: -4 }}
              className={`relative rounded-2xl p-7 bg-[#FAF7F2] dark:bg-[#0E0D0C] flex flex-col justify-between transition-shadow duration-300 ${
                plan.popular
                  ? 'border-2 border-[#D92B2B] shadow-xl'
                  : 'border border-[#141210]/10 dark:border-[#FAF7F2]/10 shadow-sm hover:shadow-lg'
              }`}
            >
              {plan.popular && (
                <span className="absolute -top-3 left-1/2 -translate-x-1/2 px-3.5 py-1 rounded-full bg-[#D92B2B] text-white font-mono text-[10px] uppercase tracking-[0.18em] font-semibold">
                  Le Plus Choisi
                </span>
              )}

              <div>
                <div className="flex items-center justify-between mb-3">
                  <span
                    className="font-mono text-[11px] uppercase tracking-[0.18em] font-medium"
                    style={{ color: plan.accent === '#141210' ? '#E09F3E' : plan.accent }}
                  >
                    {plan.badge}
                  </span>
                </div>

                <h3 className="font-serif text-2xl font-semibold text-[#141210] dark:text-[#FAF7F2] mb-2">
                  {plan.name}
                </h3>

                <p className="text-xs text-[#5C554E] dark:text-neutral-400 font-light leading-relaxed mb-6">
                  {plan.description}
                </p>

                <div className="mb-6 pb-5 border-b border-[#141210]/10 dark:border-[#FAF7F2]/10">
                  <span className="font-serif text-4xl font-semibold text-[#141210] dark:text-[#FAF7F2]">
                    {plan.price}
                  </span>
                  <span className="block text-xs text-[#5C554E] dark:text-neutral-400 mt-1">
                    {plan.subtitle}
                  </span>
                </div>

                <ul className="space-y-3 text-xs text-[#141210]/85 dark:text-neutral-300 mb-8">
                  {plan.features.map((feat) => (
                    <li key={feat} className="flex items-start gap-2.5">
                      <Check className="w-4 h-4 shrink-0 mt-0.5 text-[#16697A] dark:text-[#E09F3E]" />
                      <span>{feat}</span>
                    </li>
                  ))}
                </ul>
              </div>

              <motion.button
                type="button"
                whileTap={{ scale: 0.97 }}
                onClick={() => onSelectPlan(`${plan.name} (${plan.price})`)}
                className={`w-full py-3.5 px-4 rounded-xl text-xs uppercase tracking-[0.16em] font-semibold transition-colors inline-flex items-center justify-center gap-2 ${
                  plan.popular
                    ? 'bg-[#D92B2B] hover:bg-[#b92222] text-white'
                    : 'border border-[#141210]/20 dark:border-[#FAF7F2]/20 hover:bg-[#141210] hover:text-white dark:hover:bg-[#FAF7F2] dark:hover:text-[#141210] text-[#141210] dark:text-[#FAF7F2]'
                }`}
              >
                <span>Réserver ce plan</span>
                <ArrowUpRight className="w-3.5 h-3.5" />
              </motion.button>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
