import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  OffthreadVideo,
  Sequence,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import type { Brand, Caption, Plan, Scene } from "./types";

const isVideo = (f: string) => /\.(mp4|mov|webm|m4v)$/i.test(f);

const Lettering: React.FC<{ scene: Scene; brand: Brand }> = ({ scene, brand }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!scene.headline) return null;
  const accent = new Set((scene.accent ?? []).map((w) => w.toUpperCase()));
  const words = scene.headline.split(/\s+/);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", padding: 72 }}>
      <div
        style={{
          display: "flex",
          flexWrap: "wrap",
          justifyContent: "center",
          gap: "0 24px",
          fontFamily: brand.font,
          fontWeight: 900,
          fontSize: 112,
          lineHeight: 1.05,
          textAlign: "center",
          color: brand.text,
        }}
      >
        {words.map((w, i) => {
          const s = spring({ frame: frame - i * 3, fps, config: { damping: 14, stiffness: 140 } });
          const clean = w.replace(/[^\p{L}\p{N}]/gu, "").toUpperCase();
          return (
            <span
              key={i}
              style={{
                opacity: s,
                transform: `translateY(${(1 - s) * 40}px)`,
                color: accent.has(clean) ? brand.accent : brand.text,
                textTransform: brand.uppercase ? "uppercase" : "none",
              }}
            >
              {w}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// Legenda por palavra: a palavra falada agora fica na cor de acento.
const Captions: React.FC<{ captions: Caption[]; brand: Brand }> = ({ captions, brand }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ms = (frame / fps) * 1000;
  const i = captions.findIndex((c) => ms >= c.startMs && ms < c.endMs);
  if (i < 0) return null;
  const sameCue = (k: number) => captions[k].cue === captions[i].cue;
  let from = i;
  while (from > 0 && i - from < 1 && sameCue(from - 1)) from -= 1;
  let to = i + 1;
  while (to < captions.length && to - from < 4 && sameCue(to)) to += 1;
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 280 }}>
      <div
        style={{
          fontFamily: brand.font,
          fontWeight: 800,
          fontSize: 64,
          textAlign: "center",
          textTransform: brand.uppercase ? "uppercase" : "none",
          padding: "0 64px",
          textShadow: "0 3px 12px rgba(0,0,0,.6)",
        }}
      >
        {captions.slice(from, to).map((c, k) => (
          <span key={from + k} style={{ color: from + k === i ? brand.accent : brand.text, marginRight: 14 }}>
            {c.text.trim()}
          </span>
        ))}
      </div>
    </AbsoluteFill>
  );
};

export const Motion: React.FC<{ plan: Plan }> = ({ plan }) => {
  const brand = plan.brand!;
  let at = 0;
  return (
    <AbsoluteFill style={{ backgroundColor: brand.bg }}>
      {plan.audio ? <Audio src={staticFile(plan.audio)} /> : null}
      {plan.scenes.map((s) => {
        const d = Math.max(1, Math.round(s.dur * plan.fps));
        const from = at;
        at += d;
        return (
          <Sequence key={s.id} from={from} durationInFrames={d}>
            <AbsoluteFill style={{ backgroundColor: s.bg ?? brand.bg }}>
              {s.media ? (
                isVideo(s.media) ? (
                  <OffthreadVideo
                    src={staticFile(s.media)}
                    muted
                    style={{ width: "100%", height: "100%", objectFit: "cover" }}
                  />
                ) : (
                  <Img src={staticFile(s.media)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
                )
              ) : null}
              <Lettering scene={s} brand={brand} />
            </AbsoluteFill>
          </Sequence>
        );
      })}
      {plan.captions?.length ? <Captions captions={plan.captions} brand={brand} /> : null}
    </AbsoluteFill>
  );
};
