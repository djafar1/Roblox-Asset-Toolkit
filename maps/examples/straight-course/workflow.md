# How we built Straight Course

[Downloads](README.md) · [All screenshots](screenshots/README.md) · [Reusable instructions](../../README.md)

We kept one editable place through all four steps. The extracts below are from the creator’s prompts. The [orchard image prompt](references/Orchard-prompt.txt) and [later sheet prompts](references/Reference-prompts.txt) contain the full text used to generate the art references.

## A · Settle the entire layout

> From player height, the layout should read immediately: a broad white spawn platform, one clear drop off its front edge, and one long straight lane below. Center the spawn exit, drop, landing and lower lane on the same axis. Make the landing wide and flat.

> Can you expand the length to contain 12 future bioms, and also make the length of each biom around 25 percentage longer.

The [early grayscale layout](screenshots/layout.jpg) had six 80-stud sections and a 32-stud lane. We widened the lane and raised the shelves after the [red-line review](screenshots/measure.png). The lines indicate intent. The creator’s original 32-stud width was a design target. We measured the dimensions below in the [approved layout](screenshots/approved-layout.jpg) and carried them into the final place.

| Feature | Measured in Studio, in studs |
| --- | --- |
| Deck and six plot entrances | 112 × 54 deck, six gates with 6 clear at each opening |
| Spawn, edge, landing | (0, 8, 14) → (0, 8, 0) → (0, 0, −5) at surface level |
| Straight run | 40 between collision faces at X = −20 and +20. Decorations occupy the margins. |
| Sections | 12 × 100 along −Z, from 0 to −1,200. The finish line is at −1,193. |
| Terrace tops | 32 and 41.5 above the lower floor |

Walk off the lip and check the view down the lane. Fix the route, save the [spawn view](screenshots/approved-spawn.jpg) and get layout approval before adding art.

## B · Test the look in one area

> I approve the grayscale layout. Continue in the same open Studio place, Map, using our World Map Builder. Finish the visuals for spawn and Biome 1 as one small design sample. Keep the approved route, drop and play space.

> Keep the other biome areas in grayscale while I review this sample. The square-stud surface finish comes in the final Stud Map pass.

Use [Asset Reference Images](../../prompts/04-asset-reference-images.md) for the [six orchard studies](references/Orchard-reference.png), then [Map Asset Generator](../../prompts/03-map-assets.md) for the kit. Use 2-stud color checks on the soil and grass. Let the stepped turf project 0.48 studs past the wall. Place the red-roofed mill on the left terrace, face the stalls toward the plaza and pull tree trunks clear of the walls. Compare the [wall detail](screenshots/orchard-wall.jpg) and [player view](screenshots/orchard-player.jpg). Get the creator’s approval for the sample.

## C · Carry the approved style down the route

> I approve the colors, materials, trees and overall style in spawn and Biome 1. Continue with World Map Builder in the same Studio place, Map. Apply that workflow to all remaining biomes using our references and their intended themes.

> Also consider smaller accesories to the bioms rather than only big assets, I trust you! Do multiple passes until it is perfect!

Keep the first five approved areas fixed while refining 06–12. Alternate large landmarks and small details along both margins. Add a roof and a lab to [Moonbase](screenshots/before-lab.jpg). Connect the two ends of the [Diamond Heights bridge](screenshots/before-bridge.jpg) with a 40 × 6.6 deck at Y = 32, Z = −1,046. Keep the route underneath clear. The [sheet index](references/README.md) maps all twelve themes to their source art. The [placement list](source/placements.csv) records the 750 finished placements.

## Stud Map · Compare the same view

> Use a texture-based finish at a consistent world-space scale for the main surfaces. Align it across adjacent sections and keep flat openings and signs readable. Check a wall-to-floor seam up close and then inspect the same area from the player's camera.

> The trees should have same stud texture as you applied to the walls?

We tried 0.4, 0.5 and 0.625 studs between centers. At **0.5**, four centers fit across each color check. Apply the same image to broad prop faces, including [branches, leaves and fruit](screenshots/after-apple.jpg). Keep lettering, windows and very thin trim smooth. Compare the [smooth seam](screenshots/before-seam.jpg) with its [finished view](screenshots/after-seam.jpg), then check [player height](screenshots/after-player.jpg).

We walked all 18 waypoints across the twelve sections in Studio Play. The avatar landed around Z = −5.06 and stayed grounded for the rest of the run. The reopened release passed 14,700 floor probes and 7,197 cross-lane checks. [Camera settings and material details](source/README.md).
