import type { CSSProperties } from "react";
import Image from "next/image";
import { ArrowDown, Download, MapPin, Send, Sparkles } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Github, Linkedin } from "@/components/shared/BrandIcons";
import { getResumeLink, links, type Content, type Locale } from "@/data/content";
import { blurData } from "@/data/blur";

// 🎞️ Staggered entrance via CSS (`.rise` + delay) — zero client JS above the fold
export default function Hero({ c, locale }: { c: Content; locale: Locale }) {
  const h = c.hero;
  const socials = [
    { href: links.github, icon: Github, label: "GitHub" },
    { href: links.linkedin, icon: Linkedin, label: "LinkedIn" },
    { href: links.telegram, icon: Send, label: "Telegram" },
  ];

  return (
    <section className="relative pb-12 pt-24 sm:pb-16 sm:pt-28 md:pb-20 md:pt-32">
      <div className="grid-bg pointer-events-none absolute inset-0" />

      <div className="relative mx-auto grid max-w-6xl items-center gap-8 px-4 sm:gap-10 md:px-6 lg:grid-cols-[1.15fr_0.85fr] lg:gap-12">
        {/* 📝 Copy — `@container` lets the CTA row respond to the column width, not the viewport */}
        <div className="@container min-w-0">
          <div className="rise" style={{ "--d": "0s" } as CSSProperties}>
            <Badge variant="outline" className="h-auto gap-2 rounded-full bg-card/80 px-3.5 py-1.5 text-xs">
              <span className="relative flex size-2">
                <span className="absolute inline-flex size-full animate-ping rounded-full bg-emerald-400 opacity-75" />
                <span className="relative inline-flex size-2 rounded-full bg-emerald-500" />
              </span>
              {h.available}
            </Badge>
          </div>

          <h1 className="rise mt-5 text-3xl font-black leading-[1.15] tracking-tight text-foreground sm:text-4xl md:text-5xl lg:text-6xl" style={{ "--d": "0.1s" } as CSSProperties}>
            {h.greeting} <span className="text-gradient-animated">{h.name}</span>
            {h.suffix && (
              <>
                <br />
                {h.suffix}
              </>
            )}
          </h1>

          <p className="rise mt-4 flex flex-col items-start gap-y-1 text-lg font-semibold text-foreground/90 sm:flex-row sm:items-center sm:gap-x-3 sm:text-xl md:text-2xl" style={{ "--d": "0.2s" } as CSSProperties}>
            <span className="ltr">{h.role}</span>
            <span aria-hidden className="hidden text-muted-foreground/50 sm:inline">·</span>
            <span className="ltr">{h.roleSub}</span>
          </p>

          <p className="rise mt-5 max-w-xl text-sm leading-7 text-muted-foreground sm:text-base sm:leading-8 md:text-lg" style={{ "--d": "0.3s" } as CSSProperties}>
            {h.tagline}
          </p>

          {/* 🎯 CTAs — full-width & stacked while the column is narrower than 28rem, inline pills beyond */}
          <div className="rise mt-6 flex flex-col gap-3 @md:flex-row @md:flex-wrap @md:items-center" style={{ "--d": "0.4s" } as CSSProperties}>
            <Button asChild size="lg" className="btn-glow shine h-11 w-full gap-2 rounded-full px-6 text-sm @md:w-auto">
              <a href="#projects">
                <Sparkles data-icon="inline-start" />
                {c.ui.viewProjects}
              </a>
            </Button>
            <Button asChild size="lg" variant="outline" className="btn-glow h-11 w-full gap-2 rounded-full bg-card/80 px-6 text-sm @md:w-auto">
              <a href={getResumeLink(locale)} download>
                <Download data-icon="inline-start" />
                {c.ui.downloadResume}
              </a>
            </Button>
          </div>

          <div className="rise mt-6 flex flex-wrap items-center gap-4 text-sm text-muted-foreground" style={{ "--d": "0.5s" } as CSSProperties}>
            <span className="inline-flex items-center gap-1.5">
              <MapPin className="size-4" />
              {h.location}
            </span>
            <div className="flex items-center gap-2">
              {socials.map(({ href, icon: Icon, label }) => (
                <Button key={label} asChild variant="outline" size="icon-lg" className="btn-glow rounded-full bg-card/60">
                  <a href={href} target="_blank" rel="noopener noreferrer" aria-label={label} title={label}>
                    <Icon className="size-4" />
                  </a>
                </Button>
              ))}
            </div>
          </div>
        </div>

        {/* 🖼️ Portrait — fixed aspect ratio box, so the image never shifts layout */}
        <div className="rise-scale relative mx-auto w-full max-w-[16rem] sm:max-w-sm lg:max-w-md" style={{ "--d": "0.2s" } as CSSProperties}>
          <div className="absolute -inset-1 animate-spin-slow rounded-[2.2rem] bg-[conic-gradient(from_0deg,var(--brand),var(--brand-2),transparent_40%,transparent_60%,var(--brand))] opacity-70 will-change-transform" />
          <div className="absolute -inset-10 rounded-full sm:-inset-16 bg-[radial-gradient(circle,color-mix(in_oklch,var(--brand)_22%,transparent),transparent_70%)]" />

          <div className="relative aspect-[4/5] overflow-hidden rounded-[2rem] border border-border bg-card shadow-2xl shadow-black/20 dark:shadow-black/60">
            <Image
              src={links.photo}
              alt={h.name}
              fill
              priority
              quality={90}
              placeholder="blur"
              blurDataURL={blurData.profile}
              sizes="(max-width: 640px) 90vw, (max-width: 1024px) 24rem, 28rem"
              className="object-cover object-top"
            />
            <div className="absolute inset-x-0 bottom-0 h-1/4 bg-gradient-to-t from-background/70 to-transparent" />
          </div>

          {/* 🪄 Floating stat chips */}
          <div className="glass absolute -end-2 top-8 animate-float rounded-2xl px-3 py-2 shadow-xl sm:-end-8 sm:px-4 sm:py-3">
            <p className="ltr text-xl font-black text-foreground sm:text-2xl">{h.floatA.value}</p>
            <p className="text-xs text-muted-foreground">{h.floatA.label}</p>
          </div>
          <div className="glass absolute -start-2 bottom-12 animate-float-delayed rounded-2xl px-3 py-2 shadow-xl sm:-start-8 sm:bottom-16 sm:px-4 sm:py-3">
            <p className="text-xl font-black text-foreground sm:text-2xl">{h.floatB.value}</p>
            <p className="text-xs text-muted-foreground">{h.floatB.label}</p>
          </div>
        </div>
      </div>

      {/* 📊 Quick stats */}
      <div className="rise relative mx-auto mt-10 grid max-w-6xl grid-cols-2 gap-3 px-4 sm:mt-12 md:mt-16 md:grid-cols-4 md:px-6" style={{ "--d": "0.6s" } as CSSProperties}>
        {h.stats.map((s) => (
          <div key={s.label} className="glass group relative overflow-hidden rounded-2xl p-4 text-center sm:p-5 transition-transform duration-300 hover:-translate-y-1">
            <span className="absolute inset-x-0 top-0 h-px bg-gradient-to-r from-transparent via-brand/60 to-transparent opacity-0 transition-opacity group-hover:opacity-100" />
            <p className="text-2xl font-black text-foreground sm:text-3xl md:text-4xl">{s.value}</p>
            <p className="mt-1 text-xs text-muted-foreground sm:text-sm">{s.label}</p>
          </div>
        ))}
      </div>

      <a
        href="#about"
        aria-label={c.ui.scroll}
        className="fade-in absolute bottom-4 left-1/2 hidden -translate-x-1/2 text-muted-foreground md:block"
        style={{ "--d": "1.2s" } as CSSProperties}
      >
        <ArrowDown className="size-5 animate-bounce" />
      </a>
    </section>
  );
}
