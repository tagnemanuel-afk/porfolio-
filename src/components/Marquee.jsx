const ITEMS = ['Naissance', 'Kids Smiles', 'Grossesse', 'Famille', 'Couple & Mariage', 'Portraits d’art', 'Noir & Blanc'];

function Row({ hidden = false }) {
  return (
    <ul className="flex shrink-0 items-center gap-10 pr-10 animate-marquee" aria-hidden={hidden || undefined}>
      {ITEMS.map((item) => (
        <li key={item} className="flex items-center gap-10 whitespace-nowrap">
          <span className="font-serif text-3xl sm:text-5xl font-light italic">{item}</span>
          <span className="w-2 h-2 rounded-full bg-[#D92B2B]" />
        </li>
      ))}
    </ul>
  );
}

export default function Marquee() {
  return (
    <div
      className="group relative overflow-hidden border-y border-[#141210]/10 dark:border-[#FAF7F2]/10 bg-[#FAF7F2] dark:bg-[#0E0D0C] py-6 sm:py-8 text-[#141210] dark:text-[#FAF7F2]"
      aria-label="Spécialités du studio"
    >
      <div className="flex w-max [mask-image:linear-gradient(to_right,transparent,black_8%,black_92%,transparent)]">
        <Row />
        <Row hidden />
      </div>
    </div>
  );
}
