import React from "react";
import { AbsoluteFill, Audio, Composition, Series, staticFile } from "remotion";
import data from "./reel.json";
import { Background, Caption, Floaters, Grain, SceneWrap } from "./parts";
import { SCENES, SceneType } from "./scenes";

type SceneData = { type: SceneType; duration: number; caption?: string; [k: string]: unknown };
type ReelData = { fps: number; music?: string; scenes: SceneData[] };

const reel = data as unknown as ReelData;
const frames = (s: SceneData) => Math.max(15, Math.round(s.duration * reel.fps));

export const Reel: React.FC = () => (
  <AbsoluteFill>
    <Background />
    <Floaters />
    <Series>
      {reel.scenes.map((s, i) => {
        const Scene = SCENES[s.type] as React.FC<Record<string, unknown>>;
        const dur = frames(s);
        return (
          <Series.Sequence key={i} durationInFrames={dur}>
            <SceneWrap dur={dur}>
              <Scene {...s} dur={dur} />
            </SceneWrap>
            <Caption text={s.caption} dur={dur} />
          </Series.Sequence>
        );
      })}
    </Series>
    {reel.music ? <Audio src={staticFile(reel.music)} volume={0.5} /> : null}
    <Grain />
  </AbsoluteFill>
);

export const Root: React.FC = () => (
  <Composition
    id="Reel"
    component={Reel}
    width={1080}
    height={1920}
    fps={reel.fps}
    durationInFrames={reel.scenes.reduce((a, s) => a + frames(s), 0)}
  />
);
