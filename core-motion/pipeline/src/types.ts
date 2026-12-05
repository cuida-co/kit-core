// cue: número do bloco de legenda; a janela de palavras nunca atravessa dois blocos.
export type Caption = { text: string; startMs: number; endMs: number; cue?: number };

export type Scene = {
  id: string;
  dur: number; // segundos
  headline?: string; // lettering da cena
  accent?: string[]; // palavras do headline na cor de acento
  media?: string | null; // arquivo dentro de public/ (mp4, mov, jpg, png)
  bg?: string;
};

export type Brand = { bg: string; text: string; accent: string; font: string; uppercase: boolean };

export type Plan = {
  fps: number;
  width: number;
  height: number;
  bpm?: number | null;
  audio?: string | null; // arquivo dentro de public/
  scenes: Scene[];
  captions?: Caption[];
  brand?: Brand;
};
