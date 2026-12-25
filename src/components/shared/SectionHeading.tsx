import Reveal from "./Reveal";

type Props = { eyebrow: string; title: string; description?: string };

// 🏷️ Eyebrow + title + optional description, shared by every section
export default function SectionHeading({ eyebrow, title, description }: Props) {
  return (
    <Reveal className="mb-8 max-w-2xl sm:mb-10 md:mb-12">
      <p className="ltr mb-3 flex items-center gap-3 text-xs font-semibold tracking-[0.25em] text-brand rtl:flex-row-reverse rtl:justify-end">
        <span className="h-px w-8 bg-gradient-to-r from-brand to-brand-2" />
        {eyebrow}
      </p>
      <h2 className="text-2xl font-extrabold leading-tight tracking-tight text-foreground sm:text-3xl md:text-4xl lg:text-5xl">
        {title}
      </h2>
      {description && <p className="mt-3 text-sm leading-7 text-muted-foreground sm:text-base sm:leading-8 md:text-lg">{description}</p>}
    </Reveal>
  );
}
