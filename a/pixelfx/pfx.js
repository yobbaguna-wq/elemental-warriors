// Jembatan pixelfx (https://github.com/patch-gg/pixelfx, MIT) ke Elemental Warriors.
// Hanya efek yang dipakai game yang disalin; lihat LICENSE dan NOTICE.md di folder ini.
import { createFrame, clearFrame, createFx, composite } from "./core/index.js";
import * as big from "./fx/explosions/big-explosion.js";
import * as dark from "./fx/shadow/dark-explosion.js";
window.PFX = { createFrame, clearFrame, createFx, composite, big, dark };
