// Jembatan pixelfx (https://github.com/patch-gg/pixelfx, MIT) ke Elemental Warriors.
// Hanya efek yang dipakai game yang disalin; lihat LICENSE dan NOTICE.md di folder ini.
import { createFrame, clearFrame, createFx, composite, Rng, fit } from "./core/index.js";
import { painterFor } from "./core/fx.js";
import * as big from "./fx/explosions/big-explosion.js";
import * as dark from "./fx/shadow/dark-explosion.js";
import * as pillar from "./fx/fire/flame-pillar.js";
import * as icespk from "./fx/ice/ice-spikes.js";
import * as espike from "./fx/nature/earth-spike.js";
import * as tornado from "./fx/nature/tornado.js";
import * as thorns from "./fx/nature/thorns.js";
import * as strike from "./fx/lightning/lightning-strike.js";
import * as hands from "./fx/shadow/grasping-hands.js";
import * as sigil from "./fx/shadow/hex-sigil.js";
// v122: jurus menengah
import * as nova from "./fx/ice/frost-nova.js";
import * as snow from "./fx/ice/snowflake-burst.js";
import * as quake from "./fx/nature/quake.js";
import * as boulder from "./fx/nature/boulder.js";
import { stoneShape, drawRock } from "./fx/nature/_lib.js";
window.PFX = { createFrame, clearFrame, createFx, composite, big, dark, pillar, icespk, espike, tornado, thorns, strike, hands, sigil, nova, snow, quake, boulder, Rng, fit, painterFor, stoneShape, drawRock };
