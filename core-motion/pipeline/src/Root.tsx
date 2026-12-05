import React from "react";
import { Composition } from "remotion";
import { Motion } from "./Motion";
import type { Brand, Plan } from "./types";
import brand from "../brand.json";

const fallback: Plan = {
  fps: 30,
  width: 1080,
  height: 1920,
  scenes: [{ id: "demo", dur: 2, headline: "PLANO VAZIO" }],
};

export const Root: React.FC = () => (
  <Composition
    id="Motion"
    component={Motion as React.FC<any>}
    defaultProps={{ plan: fallback }}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={60}
    calculateMetadata={({ props }) => {
      const plan = (props as { plan: Plan }).plan;
      const frames = plan.scenes.reduce((n, s) => n + Math.max(1, Math.round(s.dur * plan.fps)), 0);
      return {
        fps: plan.fps,
        width: plan.width,
        height: plan.height,
        durationInFrames: Math.max(1, frames),
        props: { plan: { ...plan, brand: plan.brand ?? (brand as unknown as Brand) } },
      };
    }}
  />
);
