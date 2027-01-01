# A cipher chapter from a letter from Turin, 1633: the royal key of 1634, a year early

*Archivo General de Simancas, Estado, legajo 3591 (Genoa), items 181,2 (the cipher) and 183 (its decipherment of the time).*

[Español](README.es.md)

| | |
|:--|:--|
| **Cipher** | EST,LEG,3591,181,2, [PARES 6174713](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/6174713): "Capítulo cifrado de carta proveniente de Turín…", 1633 |
| **Decipherment of the time** | EST,LEG,3591,183, [PARES 3681402](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3681402): "Cap.º de la carta descifrada de Turín" |
| **Key** | Philip IV's 1634 key to the Marquis of Santa Cruz, rebuilt by **Craig Vander Galien** (Cyphersolver, `targets/santacruz1634`), used unchanged |
| **Cipher words** | 59 |
| **Sure with the published key** | 31 (52.5%) |
| **With inferred sign matches** | 40 (67.7%) |
| **With the words of the clear copy of the time** | 59 (100%) |
| **Cyphersolver notice** | [#5956](https://github.com/dbourdeau/cyphersolver/issues/5956) |

## What it says

> The King of France has written to Madama that he meant to come soon to Lyon. The French make so much noise about it; although it is not altogether certain, they keep asserting it, because they understand that their King's nearness is needed to keep the allies loyal, who, with the coming of the Lord Cardinal, are slackening in the party.

- "Madama" is very probably Christine of France, Duchess of Savoy at Turin and Louis XIII's sister (**inferred**: the chapter comes from Turin).
- "The Lord Cardinal" is the Cardinal-Infante Ferdinand, who reached Italy in 1633 on his way to Flanders. The PARES record says so, and group 146 has "S.r Card.l" written above it.
- The worry: that Louis XIII would come close to Lyon to hold on to his Italian allies, who were wavering now that the Cardinal-Infante had arrived.

## What is checked, what is inferred, what is not verified

**Checked** (seen in the PARES viewer on 1 Jan 2027, or measured here and repeatable):
- 181,2 is a chapter of 8 lines of cipher, 129 groups, with a two-line heading. Above each line is an interlinear decipherment, struck out, and a diagonal stroke crosses the whole cipher. 183 gives the text in clear.
- The published 1634 key reads this chapter. The cipher opens "H 13 113", which in that key is "el Rey de Francia" (the King of France).
- Control test (`resultados/prueba_control_v2.txt`): the key's output, unchanged, scores 0.856 similarity with the clear text of 183. The best of 200 shuffled keys scores 0.353, and an unrelated Spanish text 0.298. On the uncorrected copy v1 it already passed: 0.803 against 0.353.
- Word count (`resultados/recuento_v2.txt`): 31 of 59 whole words are sure with the key as published.
- The interlinear decipherment confirms two numbers that are not in the published key: it has "neces.º" (necesario) above 36 and "S.r Card.l" above 146.

**Inferred** (with the reason):
- 9 more words read if seven special signs of our copy are the ones Vander Galien calls Xeq (a), Darc (p), DEL (n), mbar (r), Lloop (a), n4 (c) and Vbig (null). Their values give the words of 183, but we have not seen his images (`transcripcion/correspondencias.tsv`).
- Values not in the key we used (`4401`), given by 183: 146 = señor Cardenal, 36 = necesario, 17 = l, 4r = en, tar = xa, tel = se, m = r, β = n, θ = f and pa = la. Several follow the key's pattern (*tar* = xa like *ter* = xe). **Correction (1 January 2027, issue #5956):** three more that we gave as new are already in other keys of the same Cyphersolver folder: 108 = rey (`4403`, `5484`), ir = fi (`5484`) and tun = ru (`4399`, `4402`, `4403`). We checked them in their `key.json` files.
- **Sign 17.** In keys `4402`, `4403` and `5484`, 17 is *v*, and *l* is 13. Here it occurs twice, both times in "he 17" = *del* ("del S[eño]r Card[ena]l", "afloxan del partido"). We looked at it again on the image on 1 January 2027, at about 15 times. Both times it is the same sign: a 1 and a figure like a 7 whose head closes in a small loop, with a short tail. It is not the 13 of line 1 ("H 13 113"), which has the two bowls of the 3. We keep the copy as it is (17), with the value *l* that 183 requires. It may be a different sign, a looped 7 that the published keys do not separate, or a use peculiar to this letter. It stays inferred.
- Two slips by the encipherer: "Madana" (*ad* = na) for "Madama", and "tato", without the n, for "tanto". The clear copy also adds an "el" (*el tanto ruido*) that is not in the cipher.
- The date, 1633, comes from PARES and from the context; the leaf itself is undated. If it is right, the "1634" key was already in use in 1633, in a letter that came from Turin and was filed with the correspondence of Francisco de Melo, ambassador extraordinary in Genoa.

**NOT VERIFIED:**
- The cipher heading ("Capitulo" + 12 groups) reads only in part: "de la … de …rado de Turín".
- We have not read the whole interlinear decipherment, because it is struck out. Only groups 36, 108 and 146 were compared.
- The letter the chapter comes from, and who wrote it.

## The key and how it was applied

It is a syllabary. Each syllable has a group of two or three letters, and the vowel is kept: in *pan, pen, pin, pon* = la, le, li, lo, the frame p–n stands for l; in *xar, xer, xir, xor* = ta, te, ti, to, the frame x–r stands for t. There are groups for single letters, and numbers for names (113 = rey de Francia). Craig Vander Galien rebuilt the table from Philip IV's letters to the Marquis of Santa Cruz of 1634-1635 and their decipherments of the time.

Steps:
1. Copy the groups by their shape, without reading the interlinear and with no key at hand (`transcripcion/cifra_v1.txt`, commit b755a3b).
2. Write the protocol before applying the key (`resultados/protocolo.md`, commit 6652649).
3. Apply the key unchanged.
4. Correct 13 groups of the copy by looking at the image again, by shape (`transcripcion/decisiones_v2.tsv`). For example, in this hand the r is v-shaped (*xor*, *fir*), so *ril* and *rol* are *sil* and *sol*.
5. Count.

## Files
- `transcripcion/`: copies v1 and v2 of the cipher and the clear copy, the corrections, the sign matches and the word split.
- `analisis/`: `aplicar.py`, `prueba_control.py`, `corregir.py` and `recuento.py`. Run with `python3 -I analisis/<script>.py . v2`.
- `resultados/`: protocol, literal outputs, control test and count.
- No image was downloaded: everything was looked at in the PARES viewer.

## Other people's work
- **Craig Vander Galien**: the 1634 key (`targets/santacruz1634/vandergalien/4401/key.json` in [Cyphersolver](https://github.com/dbourdeau/cyphersolver), commit af488f1; edition at https://github.com/CraigVG/santa-cruz-1632-1634-ciphers, CC BY 4.0). Without that table this would be a different piece of work.
- **Brice Dudout**: Santa Cruz key A (`santacruz1630`, K6A), of the same family, and the inventory of the Santa Cruz papers that Vander Galien credits.
- Cyphersolver vetting of 4 Nov 2026 (`research/vetting_2026-11-04`): it already described both items and the decipherment of the time.
- We have found no earlier reading of this chapter with its key.

## Licence
Texts and tables: CC BY 4.0 (`LICENSE-CC-BY-4.0.md`). Code: MIT (`LICENSE`). Images: Ministerio de Cultura, Archivo General de Simancas, via PARES.
