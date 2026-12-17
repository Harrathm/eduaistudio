/**
 * جذر Remotion — يسجل كل التركيبات المعرفة في السجل المركزي src/scenes/index.ts.
 * لماذا سجل مركزي؟ لأن كل مشاهد الدروس تعمل بنفس نقطة الدخول ونفس الإعدادات:
 *   npx remotion render src/index.tsx <compositionId> <output.mp4> --crf=18
 */
import React from "react";
import { Composition, registerRoot } from "remotion";
import { SCENES } from "./scenes";
import { VIDEO } from "./theme";
import "./fonts";

const RemotionRoot: React.FC = () => {
  // Certaines entrées du registre sont des scènes en cours de construction
  // (méta non exportée / stub). On les ignore pour ne pas bloquer le montage
  // de la racine ; seules les scènes complètes sont rendues.
  const valid = SCENES.filter((scene): scene is SceneDefinition => scene !== undefined);
  return (
    <>
      {valid.map((scene) => (
        <Composition
          key={scene.id}
          id={scene.id}
          component={scene.component as React.FC<never>}
          durationInFrames={scene.durationInFrames}
          fps={VIDEO.fps}
          width={VIDEO.width}
          height={VIDEO.height}
          defaultProps={(scene.defaultProps ?? {}) as never}
        />
      ))}
    </>
  );
};

registerRoot(RemotionRoot);
