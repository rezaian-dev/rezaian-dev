import Image from "next/image";
import { ArrowUpRight, Briefcase, Globe } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Github } from "@/components/shared/BrandIcons";
import Reveal from "@/components/shared/Reveal";
import SectionHeading from "@/components/shared/SectionHeading";
import GlowCard from "@/components/shared/GlowCard";
import type { Content, Project } from "@/data/content";
import { blurData } from "@/data/blur";
import TechIcon from "@/components/shared/TechIcon";
import { cn } from "@/lib/utils";

// 🗂️ Alternating project cards — image on one side, details on the other
export default function Projects({ c }: { c: Content }) {
  const p = c.projects;
  return (
    <section id="projects" className="relative py-14 sm:py-16 md:py-20 lg:py-24">
      <div className="pointer-events-none absolute left-1/2 top-0 h-px w-2/3 -translate-x-1/2 bg-gradient-to-r from-transparent via-brand/50 to-transparent" />
      <div className="mx-auto max-w-6xl px-4 md:px-6">
        <SectionHeading eyebrow={p.eyebrow} title={p.title} description={p.description} />
        <div className="space-y-4 sm:space-y-5">
          {p.items.map((project, i) => (
            <ProjectCard key={project.slug} project={project} index={i} ui={c.ui} />
          ))}
        </div>
      </div>
    </section>
  );
}

function ProjectCard({ project: p, index, ui }: { project: Project; index: number; ui: Content["ui"] }) {
  const reverse = index % 2 === 1;
  const isLandscape = p.size.w >= p.size.h;
  return (
    <Reveal as="article">
      <GlowCard className="group overflow-hidden">
        <div className={cn("grid md:grid-cols-2", reverse && "md:[&>*:first-child]:order-2")}>
          {/* 🖼️ Responsive media well — the complete image stays uncropped */}
          <div className="relative flex aspect-[4/3] items-center justify-center overflow-hidden bg-muted/40 sm:aspect-[16/10] md:aspect-auto md:min-h-80 md:self-stretch lg:min-h-96">
            {isLandscape && (
              <Image
                src={p.image}
                alt=""
                fill
                quality={85}
                sizes="(max-width: 767px) 100vw, 50vw"
                aria-hidden="true"
                className="pointer-events-none object-cover opacity-15 blur-xl"
              />
            )}
            <div
              className="absolute inset-0 opacity-50 transition-opacity duration-700 group-hover:opacity-80"
              style={{ background: `radial-gradient(circle at 30% 30%, ${p.accent}, transparent 65%)` }}
            />
            <div className="dots-bg absolute inset-0 opacity-40" />
            <div className="relative h-full w-full p-3 sm:p-5 md:p-6">
              <Image
                src={p.image}
                alt={p.title}
                fill
                quality={85}
                placeholder="blur"
                blurDataURL={blurData[p.slug as keyof typeof blurData]}
                sizes="(max-width: 767px) 100vw, 50vw"
                className="rounded-2xl object-contain shadow-2xl shadow-black/30 ring-1 ring-foreground/10 transition-transform duration-700 ease-out group-hover:scale-[1.02]"
              />
            </div>
          </div>

          {/* 📝 Details */}
          <div className="flex min-w-0 flex-col p-5 sm:p-6 lg:p-8">
            {/* 🏷️ Type + client tags — one wrapping row, nothing overlaps */}
            <div className="mb-3 flex flex-wrap items-center gap-2">
              <Badge variant="outline" className="ltr h-auto rounded-full px-2.5 py-1 text-[11px] font-semibold sm:text-xs">
                {p.type}
              </Badge>
              {p.client && (
                <Badge className="h-auto gap-1.5 rounded-full bg-amber-400 px-2.5 py-1 text-[11px] font-bold text-slate-950 hover:bg-amber-400 sm:text-xs">
                  <Briefcase className="size-3.5" />
                  {ui.clientProject}
                </Badge>
              )}
            </div>
            <p className="text-xs text-muted-foreground sm:text-sm">{p.subtitle}</p>
            <h3 className="mt-1 text-xl font-black tracking-tight text-foreground sm:text-2xl lg:text-3xl">{p.title}</h3>
            <p className="mt-3 text-sm leading-7 text-foreground/80 md:text-base md:leading-8">{p.description}</p>

            {p.metrics.length > 0 && (
              <div className={cn("mt-4 grid gap-2", p.metrics.length === 4 ? "grid-cols-2 lg:grid-cols-4" : "grid-cols-2 sm:grid-cols-3")}>
                {p.metrics.map((m) => (
                  <div key={m.label} className="min-w-0 rounded-xl border bg-background/50 p-2.5 text-center transition-colors group-hover:border-brand/30">
                    <p className="text-lg font-black text-foreground md:text-xl">{m.value}</p>
                    <p className="ltr break-words text-[10px] leading-tight text-muted-foreground sm:text-[11px]">{m.label}</p>
                  </div>
                ))}
              </div>
            )}

            <div className="mt-4 flex flex-wrap gap-1.5">
              {p.stack.map((s) => (
                <Badge key={s} variant="secondary" className="ltr h-auto gap-1.5 rounded-full px-2.5 py-1 text-[11px] font-medium sm:text-xs">
                  <TechIcon name={s} className="size-3.5" />
                  {s}
                </Badge>
              ))}
            </div>

            <div className="mt-auto flex flex-col gap-2 pt-5 sm:flex-row sm:flex-wrap sm:items-center">
              {p.demo && (
                <div className="flex w-full min-w-0 flex-col items-stretch gap-1.5 sm:w-auto sm:items-start">
                  <Button asChild size="lg" className="btn-glow h-11 w-full rounded-full px-5 sm:w-auto">
                    <a href={p.demo} target="_blank" rel="noopener noreferrer">
                      <Globe data-icon="inline-start" className="size-4" />
                      {ui.liveWebsite}
                      <ArrowUpRight data-icon="inline-end" className="rtl:-scale-x-100" />
                    </a>
                  </Button>
                </div>
              )}
              {p.github && (
                <Button asChild size="lg" variant={p.demo ? "outline" : "default"} className="btn-glow h-11 w-full rounded-full px-5 sm:w-auto">
                  <a href={p.github} target="_blank" rel="noopener noreferrer">
                    <Github data-icon="inline-start" className="size-4" />
                    {ui.sourceCode}
                    <ArrowUpRight data-icon="inline-end" className="transition-transform group-hover:-translate-y-0.5 group-hover:translate-x-0.5 rtl:-scale-x-100 rtl:group-hover:-translate-x-0.5" />
                  </a>
                </Button>
              )}
            </div>
          </div>
        </div>
      </GlowCard>
    </Reveal>
  );
}
