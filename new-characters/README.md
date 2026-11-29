# Add a character yourself

Put two files in this folder and the village does the rest by itself: it cuts out the picture, makes the aura and the
face badge, adds the character to Tsunade's shop with its hidden mission, checks the whole app still works, and
publishes it. About 10 minutes later the character is in the shop. Open the app twice, or close it and open it again,
to get the new version.

## 1. The picture

Make it in Gemini the same way as the others: you, full body, head to toe, on a plain light grey background, nothing
touching the edges. Save it with a short name made of letters only, for example `todoroki.jpg`. A .png or .webp file
works too. Use the full-size download, because a small preview looks soft on the stage.

## 2. The text file

Make a file with the **same name** ending in `.txt`, for example `todoroki.txt`, with these lines:

```
name: Shoto Todoroki
anime: My Hero Academia
rarity: rare
mission: reps 3000
```

You can add these lines too (all optional):

```
shelf: original            (bonus is the default)
short name: Todoroki       (shown on the "as ..." button; otherwise the first word of the name)
mission name: Half-Cold, Half-Hot
hint: Fire on one side. Ice on the other.
effect: red                (red, orange, gold, green, blue, purple or white)
color: #ff5a3c             (otherwise taken from the aura)
```

Use `effect` when the picture has fire, lightning or energy sticking out from the body. The parts of it outside the body
then go on the aura layer, so they grow with the day's charge like on the other characters.

**Rarity** sets the price and the bounty: common 400, uncommon 800, rare 1,500, epic 2,500, legendary 4,000 Ryō.

## 3. The mission

Write one kind from this list, then a number. Every mission counts only from the day after the character is added.

| Write | The mission |
|---|---|
| `reps 3000` | Log 3,000 reps |
| `reps-one-day 200` | 200 reps or more in a single day |
| `sets-one-day 10` | 10 sets in a single day |
| `set-days 20` | Sets on 20 different days |
| `set-days-row 14` | Sets 14 days in a row (rest days too) |
| `missions 20` | Finish 20 workout missions |
| `tests 6` | Finish 6 Friday tests |
| `new-max-tests 3` | A new max on 3 Friday tests |
| `study-hours 100` | Study 100 hours in total |
| `study-week 35` | Study 35 hours in one Sunday-to-Saturday week |
| `study-full-days 15` | Reach the full study target on 15 days |
| `good-nights 15` | 15 good nights (not in a row) |
| `good-nights-row 10` | 10 good nights in a row |
| `all-scrolls 20` | 20 days with all three scrolls complete |
| `xp 5000` | Earn 5,000 XP |

## 4. Upload

In the GitHub app or on github.com, open this folder (`new-characters`), choose **Add file → Upload files**, add both
files, and tap **Commit changes**. You can add several characters at once, each with its own picture and text file.

## If something is wrong

Nothing is changed and nothing breaks. GitHub emails you that the run failed. Open the repository's **Actions** tab,
tap the failed **Add new characters** run, and the summary says exactly what to fix (a missing line, a misspelt
mission, a name that is already taken). Fix the text file (tap it, then the pencil) or upload again.

Every character added from here is listed in `ADDED.md`.
