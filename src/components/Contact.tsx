import { Download, Mail, Phone, Send } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Github, Linkedin } from "@/components/shared/BrandIcons";
import Reveal from "@/components/shared/Reveal";
import { getResumeLink, links, type Content, type Locale } from "@/data/content";

// 📬 CTA card with all contact channels
export default function Contact({ c, locale }: { c: Content; locale: Locale }) {
  const t = c.contact;
  const channels = [
    { label: t.channels.email, value: links.email, href: `mailto:${links.email}`, icon: Mail },
    { label: t.channels.phone, value: t.phoneDisplay, href: `tel:${links.phone}`, icon: Phone },
    { label: t.channels.telegram, value: "@rezaian_dev", href: links.telegram, icon: Send },
    { label: t.channels.linkedin, value: "in/mr-rezaian", href: links.linkedin, icon: Linkedin },
    { label: t.channels.github, value: "rezaian-dev", href: links.github, icon: Github },
  ];

  return (
    <section id="contact" className="relative py-14 sm:py-16 md:py-20 lg:py-24">
      <div className="mx-auto max-w-6xl px-4 md:px-6">
        <Reveal>
          <div className="relative overflow-hidden rounded-2xl border bg-gradient-to-br from-brand/15 via-card to-brand-2/10 p-5 shadow-2xl shadow-brand/10 sm:rounded-3xl sm:p-6 md:p-8 lg:p-10">
            <div className="grid-bg pointer-events-none absolute inset-0 opacity-60" />
            <div className="pointer-events-none absolute -end-32 -top-32 size-[28rem] animate-blob rounded-full bg-[radial-gradient(circle,color-mix(in_oklch,var(--brand)_28%,transparent),transparent_65%)] will-change-transform" />
            <div className="pointer-events-none absolute -bottom-32 -start-32 size-[28rem] animate-blob-slow rounded-full bg-[radial-gradient(circle,color-mix(in_oklch,var(--brand-2)_24%,transparent),transparent_65%)] will-change-transform" />

            <div className="relative grid items-center gap-6 sm:gap-8 lg:grid-cols-[minmax(0,1.2fr)_minmax(0,1fr)]">
              <div className="@container min-w-0">
                <p className="ltr text-xs font-semibold tracking-[0.25em] text-brand rtl:text-right">{t.eyebrow}</p>
                <h2 className="mt-3 text-2xl font-black leading-tight tracking-tight text-foreground sm:text-3xl md:text-4xl lg:text-5xl">
                  {t.titleA}
                  <br />
                  <span className="text-gradient-animated">{t.titleB}</span>
                </h2>
                <p className="mt-4 max-w-lg text-pretty text-sm leading-7 text-muted-foreground sm:text-base sm:leading-8 md:text-lg">{t.text}</p>
                {/* 🎯 CTAs — full-width & stacked while the column is narrower than 28rem, inline pills beyond */}
                <div className="mt-6 flex flex-col gap-3 @md:flex-row @md:flex-wrap @md:items-center">
                  <Button asChild size="lg" className="btn-glow shine h-11 w-full gap-2 rounded-full px-6 text-sm @md:w-auto">
                    <a href={`mailto:${links.email}`}>
                      <Mail data-icon="inline-start" />
                      {c.ui.sendEmail}
                    </a>
                  </Button>
                  <Button asChild size="lg" variant="outline" className="btn-glow h-11 w-full gap-2 rounded-full bg-background/50 px-6 text-sm @md:w-auto">
                    <a href={getResumeLink(locale)} download>
                      <Download data-icon="inline-start" />
                      {c.ui.downloadResume}
                    </a>
                  </Button>
                </div>
              </div>

              <ul className="grid min-w-0 gap-2">
                {channels.map(({ label, value, href, icon: Icon }, i) => (
                  <Reveal key={label} delay={i * 0.06} as="li">
                    <a
                      href={href}
                      target={href.startsWith("http") ? "_blank" : undefined}
                      rel="noopener noreferrer"
                      className="group flex items-center gap-3 rounded-2xl border bg-background/70 px-3 py-3 transition-[transform,border-color,box-shadow] duration-300 hover:-translate-y-0.5 hover:border-brand/50 hover:shadow-lg hover:shadow-brand/10 sm:gap-4 sm:px-5 sm:py-4"
                    >
                      <span className="grid size-9 shrink-0 place-items-center rounded-xl bg-accent text-brand transition-all duration-300 group-hover:bg-brand group-hover:text-white group-hover:shadow-lg group-hover:shadow-brand/40">
                        <Icon className="size-5" />
                      </span>
                      <span className="min-w-0 flex-1">
                        <span className="block text-xs text-muted-foreground">{label}</span>
                        <span className="ltr block truncate font-semibold text-foreground rtl:text-right text-[0.8125rem] sm:text-base" title={value}>{value}</span>
                      </span>
                    </a>
                  </Reveal>
                ))}
              </ul>
            </div>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
