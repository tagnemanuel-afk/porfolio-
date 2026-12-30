import { useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { MessageCircle, Mail, MapPin, Camera, CheckCircle2, Send, CalendarDays } from 'lucide-react';
import { STUDIO_INFO } from '../data/plans';

export default function Contact({ selectedPlan }) {
  const [form, setForm] = useState({
    name: '',
    phone: '',
    email: '',
    plan: '',
    message: '',
  });
  const [error, setError] = useState('');
  const [submitted, setSubmitted] = useState(false);

  useEffect(() => {
    if (selectedPlan) {
      setForm((prev) => ({
        ...prev,
        plan: selectedPlan,
        message: `Bonjour Ariane Photography,\n\nJe souhaite réserver le ${selectedPlan}. Quelles sont vos disponibilités ?\n\nMerci !`,
      }));
    }
  }, [selectedPlan]);

  const buildSummary = () =>
    [
      'Réservation Ariane Photography (KidSmiles)',
      '',
      `Nom : ${form.name.trim() || 'Non précisé'}`,
      `Téléphone : ${form.phone.trim() || 'Non précisé'}`,
      `Email : ${form.email.trim() || 'Non précisé'}`,
      `Plan : ${form.plan || 'Séance photo'}`,
      '',
      form.message.trim() || 'Demande de renseignements',
    ].join('\n');

  const validate = () => {
    if (!form.name.trim() || !form.phone.trim() || !form.email.trim() || !form.plan || !form.message.trim()) {
      return 'Veuillez remplir tous les champs obligatoires (*).';
    }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email.trim())) {
      return 'Veuillez saisir une adresse email valide.';
    }
    return '';
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const problem = validate();
    setError(problem);
    if (problem) return;

    const subject = encodeURIComponent(`Demande de séance — ${form.plan}`);
    const body = encodeURIComponent(buildSummary());
    window.location.href = `mailto:${STUDIO_INFO.email}?subject=${subject}&body=${body}`;
    setSubmitted(true);
  };

  const handleWhatsAppSend = () => {
    const text = encodeURIComponent(buildSummary());
    window.open(`https://wa.me/${STUDIO_INFO.whatsappNumber}?text=${text}`, '_blank', 'noopener,noreferrer');
  };

  return (
    <section
      id="contact"
      className="scroll-mt-16 py-24 sm:py-32 px-5 sm:px-8 bg-[#F1ECE3]/75 dark:bg-[#181614]/60 border-t border-[#141210]/10 dark:border-[#FAF7F2]/10"
    >
      <div className="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-16">
        {/* Left Info */}
        <motion.div
          initial={{ opacity: 0, y: 24 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.2 }}
          transition={{ duration: 0.7 }}
          className="lg:col-span-5"
        >
          <span className="font-mono text-xs uppercase tracking-[0.28em] text-[#D92B2B] font-medium block mb-3">
            04 — Contact &amp; Réservation
          </span>
          <h2 className="font-serif text-4xl sm:text-5xl font-normal text-[#141210] dark:text-[#FAF7F2] mb-6">
            Parlons de votre <span className="italic font-light text-[#16697A] dark:text-[#E09F3E]">séance</span>
          </h2>
          <p className="text-sm sm:text-base text-[#5C554E] dark:text-neutral-400 font-light leading-relaxed mb-10">
            Réservez votre date directement via le formulaire ou démarrez une conversation instantanée sur WhatsApp.
          </p>

          <div className="space-y-6 text-sm">
            <div className="flex items-start gap-4">
              <div className="p-3 rounded-xl bg-[#16697A]/10 text-[#16697A] dark:text-[#E09F3E] shrink-0">
                <MessageCircle className="w-5 h-5" />
              </div>
              <div>
                <p className="font-mono text-[10px] uppercase tracking-[0.2em] text-[#5C554E] dark:text-neutral-400">
                  WhatsApp Direct
                </p>
                <a
                  href={`https://wa.me/${STUDIO_INFO.whatsappNumber}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="font-semibold text-base text-[#141210] dark:text-white hover:text-[#D92B2B] transition-colors mt-0.5 block"
                >
                  {STUDIO_INFO.whatsappDisplay}
                </a>
              </div>
            </div>

            <div className="flex items-start gap-4">
              <div className="p-3 rounded-xl bg-[#D92B2B]/10 text-[#D92B2B] shrink-0">
                <Mail className="w-5 h-5" />
              </div>
              <div>
                <p className="font-mono text-[10px] uppercase tracking-[0.2em] text-[#5C554E] dark:text-neutral-400">
                  Email
                </p>
                <a
                  href={`mailto:${STUDIO_INFO.email}`}
                  className="font-medium text-[#141210] dark:text-white hover:text-[#D92B2B] transition-colors mt-0.5 block"
                >
                  {STUDIO_INFO.email}
                </a>
              </div>
            </div>

            <div className="flex items-start gap-4">
              <div className="p-3 rounded-xl bg-[#E09F3E]/15 text-[#b87a1e] dark:text-[#E09F3E] shrink-0">
                <MapPin className="w-5 h-5" />
              </div>
              <div>
                <p className="font-mono text-[10px] uppercase tracking-[0.2em] text-[#5C554E] dark:text-neutral-400">
                  Zone d’intervention
                </p>
                <p className="font-medium text-[#141210] dark:text-white mt-0.5">{STUDIO_INFO.location}</p>
              </div>
            </div>

            <div className="flex items-start gap-4">
              <div className="p-3 rounded-xl bg-[#16697A]/10 text-[#16697A] dark:text-[#E09F3E] shrink-0">
                <CalendarDays className="w-5 h-5" />
              </div>
              <div>
                <p className="font-mono text-[10px] uppercase tracking-[0.2em] text-[#5C554E] dark:text-neutral-400">
                  Disponibilités
                </p>
                <p className="font-medium text-[#141210] dark:text-white mt-0.5">{STUDIO_INFO.availability}</p>
              </div>
            </div>

            <div className="flex items-start gap-4">
              <div className="p-3 rounded-xl bg-[#141210]/5 dark:bg-white/10 text-[#141210] dark:text-white shrink-0">
                <Camera className="w-5 h-5" />
              </div>
              <div>
                <p className="font-mono text-[10px] uppercase tracking-[0.2em] text-[#5C554E] dark:text-neutral-400">
                  Instagram
                </p>
                <a
                  href={`https://www.instagram.com/${STUDIO_INFO.instagram.replace('@', '')}/`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="font-medium text-[#141210] dark:text-white hover:text-[#D92B2B] transition-colors mt-0.5 block"
                >
                  {STUDIO_INFO.instagram}
                </a>
              </div>
            </div>
          </div>
        </motion.div>

        {/* Right Form */}
        <motion.div
          initial={{ opacity: 0, y: 24 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.2 }}
          transition={{ duration: 0.7, delay: 0.1 }}
          className="lg:col-span-7"
        >
          <form
            onSubmit={handleSubmit}
            noValidate
            className="p-6 sm:p-10 rounded-2xl bg-[#FAF7F2] dark:bg-[#0E0D0C] border border-[#141210]/10 dark:border-[#FAF7F2]/10 shadow-sm space-y-5"
          >
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-5">
              <div>
                <label htmlFor="name" className="block font-mono text-[10px] uppercase tracking-[0.2em] text-[#5C554E] dark:text-neutral-400 mb-2">
                  Nom complet *
                </label>
                <input
                  id="name"
                  type="text"
                  value={form.name}
                  onChange={(e) => setForm({ ...form, name: e.target.value })}
                  placeholder="Votre nom"
                  className="w-full px-4 py-3.5 rounded-xl bg-[#F1ECE3]/60 dark:bg-[#181614] border border-[#141210]/15 dark:border-[#FAF7F2]/15 text-sm text-[#141210] dark:text-white focus:outline-none focus:border-[#D92B2B] transition-colors"
                />
              </div>

              <div>
                <label htmlFor="phone" className="block font-mono text-[10px] uppercase tracking-[0.2em] text-[#5C554E] dark:text-neutral-400 mb-2">
                  Téléphone / WhatsApp *
                </label>
                <input
                  id="phone"
                  type="tel"
                  value={form.phone}
                  onChange={(e) => setForm({ ...form, phone: e.target.value })}
                  placeholder="+33 7 67 69 16 87"
                  className="w-full px-4 py-3.5 rounded-xl bg-[#F1ECE3]/60 dark:bg-[#181614] border border-[#141210]/15 dark:border-[#FAF7F2]/15 text-sm text-[#141210] dark:text-white focus:outline-none focus:border-[#D92B2B] transition-colors"
                />
              </div>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-5">
              <div>
                <label htmlFor="email" className="block font-mono text-[10px] uppercase tracking-[0.2em] text-[#5C554E] dark:text-neutral-400 mb-2">
                  Adresse email *
                </label>
                <input
                  id="email"
                  type="email"
                  value={form.email}
                  onChange={(e) => setForm({ ...form, email: e.target.value })}
                  placeholder="vous@exemple.com"
                  className="w-full px-4 py-3.5 rounded-xl bg-[#F1ECE3]/60 dark:bg-[#181614] border border-[#141210]/15 dark:border-[#FAF7F2]/15 text-sm text-[#141210] dark:text-white focus:outline-none focus:border-[#D92B2B] transition-colors"
                />
              </div>

              <div>
                <label htmlFor="plan" className="block font-mono text-[10px] uppercase tracking-[0.2em] text-[#5C554E] dark:text-neutral-400 mb-2">
                  Plan souhaité *
                </label>
                <select
                  id="plan"
                  value={form.plan}
                  onChange={(e) => setForm({ ...form, plan: e.target.value })}
                  className="w-full px-4 py-3.5 rounded-xl bg-[#F1ECE3]/60 dark:bg-[#181614] border border-[#141210]/15 dark:border-[#FAF7F2]/15 text-sm text-[#141210] dark:text-white focus:outline-none focus:border-[#D92B2B] transition-colors"
                >
                  <option value="">Choisissez un plan...</option>
                  <option value="Pack Naissance (160 €)">Pack Naissance (160 €)</option>
                  <option value="Pack Kids Smiles (130 €)">Pack Kids Smiles (130 €)</option>
                  <option value="Pack Studio Signature (190 €)">Pack Studio Signature (190 €)</option>
                  <option value="Famille, Grossesse & Mariage (Dès 220 €)">Famille, Grossesse &amp; Mariage (Dès 220 €)</option>
                </select>
              </div>
            </div>

            <div>
              <label htmlFor="message" className="block font-mono text-[10px] uppercase tracking-[0.2em] text-[#5C554E] dark:text-neutral-400 mb-2">
                Détails de votre séance *
              </label>
              <textarea
                id="message"
                rows={4}
                value={form.message}
                onChange={(e) => setForm({ ...form, message: e.target.value })}
                placeholder="Date souhaitée, nombre de personnes, ambiance souhaitée..."
                className="w-full px-4 py-3.5 rounded-xl bg-[#F1ECE3]/60 dark:bg-[#181614] border border-[#141210]/15 dark:border-[#FAF7F2]/15 text-sm text-[#141210] dark:text-white focus:outline-none focus:border-[#D92B2B] transition-colors resize-none"
              />
            </div>

            {error && (
              <p role="alert" className="text-xs text-[#D92B2B] font-medium">
                {error}
              </p>
            )}

            <AnimatePresence>
              {submitted && (
                <motion.div
                  initial={{ opacity: 0, y: 8 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0 }}
                  className="flex items-center gap-3 p-4 rounded-xl bg-[#16697A]/10 text-[#16697A] dark:text-[#E09F3E] text-xs font-medium"
                >
                  <CheckCircle2 className="w-5 h-5 shrink-0" />
                  <span>Votre messagerie s’est ouverte avec la demande pré-remplie : il ne reste qu’à cliquer sur « Envoyer ». Rien ne s’est ouvert ? Utilisez le bouton WhatsApp.</span>
                </motion.div>
              )}
            </AnimatePresence>

            <div className="flex flex-col sm:flex-row gap-3 pt-2">
              <motion.button
                type="submit"
                whileTap={{ scale: 0.98 }}
                className="flex-1 py-4 px-6 rounded-xl bg-[#D92B2B] hover:bg-[#b92222] text-white text-xs uppercase tracking-[0.18em] font-semibold transition-colors inline-flex items-center justify-center gap-2"
              >
                <Send className="w-4 h-4" />
                <span>Envoyer par email</span>
              </motion.button>

              <motion.button
                type="button"
                whileTap={{ scale: 0.98 }}
                onClick={handleWhatsAppSend}
                className="py-4 px-6 rounded-xl bg-[#16697A] hover:bg-[#125563] text-white text-xs uppercase tracking-[0.16em] font-semibold transition-colors inline-flex items-center justify-center gap-2"
              >
                <MessageCircle className="w-4 h-4" />
                <span>Envoyer sur WhatsApp</span>
              </motion.button>
            </div>
          </form>
        </motion.div>
      </div>
    </section>
  );
}
