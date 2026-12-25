import { Badge } from "@/components/ui/badge";
import Reveal from "@/components/shared/Reveal";
import SectionHeading from "@/components/shared/SectionHeading";
import GlowCard from "@/components/shared/GlowCard";
import TechIcon from "@/components/shared/TechIcon";
import type { Content } from "@/data/content";

const marquee = [
  "React", "Next.js", "TypeScript", "Tailwind CSS", "shadcn/ui", "MongoDB", "Redis", "Zod", "Playwright",
  "SWR", "React Hook Form", "MUI", "Vite", "Git", "RSC", "ISR", "SEO", "A11y", "RTL",
];

// 🧰 Skill groups as shadcn badges with official brand marks
export default function Skills({ c }: { c: Content }) {
  const s = c.skills;
  return (
    <section id="skills" className="relative py-14 sm:py-16 md:py-20 lg:py-24">
      <div className="mx-auto max-w-6xl px-4 md:px-6">
        <SectionHeading eyebrow={s.eyebrow} title={s.title} description={s.description} />

        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {s.groups.map((g, i) => (
            <Reveal key={g.group} delay={i * 0.07}>
              <GlowCard className="h-full p-5 sm:p-6">
                <p className="ltr text-xs font-semibold tracking-[0.2em] text-brand rtl:text-right">{g.group}</p>
                <ul className="mt-3 flex flex-wrap gap-1.5">
                  {g.items.map((item) => (
                    <li key={item}>
                      <Badge
                        variant="outline"
                        className="ltr h-auto gap-1.5 rounded-xl bg-background/50 px-3 py-1.5 text-xs font-medium sm:text-sm [&>svg]:size-4! transition-all duration-300 hover:-translate-y-0.5 hover:border-brand/60 hover:bg-brand/10 hover:text-foreground"
                      >
                        <TechIcon name={item} />
                        {item}
                      </Badge>
                    </li>
                  ))}
                </ul>
              </GlowCard>
            </Reveal>
          ))}
        </div>
      </div>

      {/* 🎠 Infinite brand-mark marquee — pauses on hover */}
      <div dir="ltr" className="relative mt-10 overflow-hidden py-3 [mask-image:linear-gradient(90deg,transparent,#000_15%,#000_85%,transparent)]">
        <div className="flex w-max animate-marquee gap-3 hover:[animation-play-state:paused]">
          {[...marquee, ...marquee].map((item, i) => (
            <span
              key={i}
              className="inline-flex items-center gap-2 rounded-full border bg-card/60 px-4 py-2 text-xs font-semibold sm:text-sm text-muted-foreground transition-all duration-300 hover:-translate-y-1 hover:border-brand/50 hover:text-foreground hover:shadow-[0_8px_30px_-8px_var(--brand)]"
            >
              <TechIcon name={item} className="size-[18px]" />
              {item}
            </span>
          ))}
        </div>
      </div>
    </section>
  );
}
