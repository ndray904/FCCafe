<p align="center"><img src="thumb.png" alt="Friendly Cat Cafe, a dollhouse cafe full of cartoon cats" width="720"></p>

# Friendly Cat Cafe

### 🐾 [Play It Here](https://ndray904.github.io/FCCafe/)

A cozy virtual cat cafe that runs in the browser. Soft, toon-shaded cartoon cats live by themselves in a cafe, a play room, a cat-shaped upstairs bedroom and a garden, each with their own personality. There's nothing to win and nothing to lose: it's made for relaxing. It's the sister game to [Friendly Fish Tank](https://github.com/ndray904/FFTank).

## Try it

Open `index.html` in a recent browser. There's nothing to install, but you need an internet connection, because the 3D library and font load from the web.

## What's inside

- **83 cats**, one for every breed and variety on [TICA's list](https://tica.org/ticas-breeds/browse-all-breeds/) apart from its two household entries, all round with big toy eyes: folded and curled ears, bobtails, short legs, curly coats, wrinkly Sphynxes and more
- **A Breeds book** where you can invite any breed to the garden gate. New cats also turn up by themselves
- **Cats that go where they please**: they climb shelves and towers, squeeze through the cat flap, climb up to the bedroom and the perch between its ears, nap, groom, watch the rain and make friends
- **An upstairs shaped like a cat's head**, with ears, whiskers, star wallpaper, little beds, a library and a window seat for watching the moon
- **A soft brush**: pick a cat, the view comes close, and you brush its fur while it purrs. Every cat has a favorite spot to find
- **Petting and slow blinks**: stroke any cat and it leans in and purrs. Every cat has a favorite place to be petted, and holding still gets you a slow blink, which is how cats say "I love you"
- **Quirks and dreams**: every cat has two funny habits to notice, such as singing, sneezing twice or wiggling both ears while asleep. Sleeping cats dream about their own day: the toy they chased, a friend they saw, a treat you baked
- **Cat customers**: cats come up the flower path, take a stool and order a treat. Serve something from the case or bake it fresh, and one of your own cats carries it over on their head. Nobody gets impatient, and anything makes them happy. Regulars have a usual, and may want to move in
- **Call a cat**: tap the bell, pick a face, and they come over to say hello. Cats who know you well come right away. Others like to think about it first
- **Little stories**: sharing a box, a cupcake heist, a flower for a friend, a parade, hide and seek, and tucking in a sleepy friend. They happen by themselves, and the diary remembers them
- **Bring in your own cat**: design a cat by coat, colors, markings, eyes, shape, personality and habits, with a live preview. Or start from a photo and tap the fur, eyes and nose to match their colors. There are 13 coats, including marbled and mackerel tabby. The photo stays on the device. Your cat then arrives at the garden gate
- **Outfits**: scarves, bows, bandanas, bell collars, flower garlands and three sweaters, in a few colors each. Buy one in the Shop and any cat can wear it, together with a hat. Clothes bend with the body, and front pieces hang and swing as a cat walks
- **Six toys to play with together**: a Yarn Ball, Fish Wand, Bouncy Spring, Rainbow Coil, Wind-Up Mouse and Bubbles. Sometimes a cat brings one back to you
- **Things to arrange** in the cafe, play room and garden, each in three colors
- **Baking**: a movable little oven, twelve treats, six icings and six toppings. Stir with a finger, watch them rise, decorate, and serve. Every cat has one favorite treat to discover. Nothing can burn, and it waits if you leave
- **Birthdays**: every cat has a day you can change. Throw a party with hats, balloons and confetti, with or without a cake baked in your oven
- **Keepsakes**: cats carry you 24 different little gifts, kept in an album and shown on a wall shelf
- **Kitten days**: a basket of kittens visits for about 12 minutes, and the older cats look after them
- **A safety net**: if one small part goes wrong, the rest carries on, and a short technical note is kept with the save (`trouble`) so it can be fixed
- **Four seasonal sets** for spring, summer, fall and winter, each with six decorations, two things to wear, petals, fireflies, leaves or snow, and a garland to hang
- **Paw-print cookies** that cats leave as thank-yous, to spend in the shop. Or set everything to free
- **Snack time** in the cafe
- **Light and weather**: day, sunset, night or by the clock, and gentle rain
- **Cafe sounds and soft music**, all generated live in the browser
- **Photo mode** with Plain, Print, Postcard and Storybook styles, a Smile! button, and captions that say what is really happening
- **A cafe diary** that fills itself in with new arrivals, friendships and first times, and keeps your photos and notes
- **Relax mode**, with a slow wandering camera and a sleep timer

## Controls

| To | Do this |
|---|---|
| Zoom | Scroll, pinch, or use + and −. Or hold one finger still and move another up or down |
| Move the view | Drag. Or hold one finger still and move another left or right |
| Turn the view | Right-drag, or twist two fingers |
| Say hello | Tap a cat |
| Pet a cat | Stroke it with your finger |
| Get a slow blink | Hold your finger still on a cat |
| Hear about a dream | Tap a sleeping cat's dream cloud |
| Call the cats | Tap the floor |
| Collect a cookie | Tap it |
| Move a thing | Press and hold it until it shakes, then drag. Go toward the edge of the screen and the view comes along |
| Bake | Press and hold the oven, then tap Bake (or Bake a Treat in My Cafe) |
| Move a wall piece | Press and hold it, or choose Decorate the Walls in My Cafe, then drag it along the wall |
| Put a photo in a frame | Select the frame in the wall view and tap Add Photo |
| Throw a toy | Open Toys, then tap a spot, or grab the toy and flick |
| Play with the Fish Wand | Open Toys, then hold the stick and move it. The fish trails behind |
| Take a toy outside | While playing, tap Garden or Upstairs. Toys stay where you take them out |
| Move the view while playing | Drag anywhere except the toy or the stick |

## How it's built

The whole game is one page, `index.html`: plain JavaScript with [Three.js](https://threejs.org). The cats, furniture, sounds and music are all made in code, so there are no image, model or audio files. `thumb.png` is only the preview picture.

`index.html` is put together from the files in `src/`, so make changes there and then run:

```
python3 src/build.py
```

| File | What it holds |
|---|---|
| `src/head.html` | The page, buttons, menus and styles |
| `src/pre.js` | Setup and small helpers |
| `src/main.js` | The home, how cats move and spend their days, menus, music, photos, diary and saving |
| `src/breeds.js` | Every cat: breed, name, colors, personality |
| `src/cats_patch.py` | Coats, fur, ears, tails and body shapes |
| `src/title.js`, `src/title.html`, `src/logo.py` | The title screen and its letters |
| `src/visitors.js` | Butterflies, the birdhouse bird, the hedgehog and the snail |
| `src/decor.js` | Wall pieces, photos in frames, wallpaper and the face-on wall view |
| `src/joys.js` | Birthdays, keepsakes and kitten days |
| `src/stories.js` | Little stories the cats act out, and calling a cat over |
| `src/customers.js` | Cat customers: the flower path, orders, serving, tips and the guest book |
| `src/oven.js` | The oven, treats, baking steps and favorite treats |
| `src/moments.js` | Cat piles, kneading, washing friends, dreams and swinging plants |
| `src/cozy.js` | The living counter, the door bell and rainy days |
| `src/walls.js` | Pictures, shelves, plants, lanterns and flowers on the walls |
| `src/style.py` | The art style: warm outlines, soft shading, highlights and wallpaper |
| `src/seasons.js` | Seasonal decorations and hats |
| `src/outfits.js` | Outfits: the clothes, how they hang and swing, the Shop shelf and the wardrobe |
| `src/design.js` | Bring In Your Own Cat: the designer, and matching colors from a photo |
| `src/gifts.js` | The 24 keepsakes, and their album pictures |
| `src/natural.py` | The cats' softer, slightly more real look: fur, irises, eyelids, muzzles and proportions. The last step of the build |
| `src/art.js` | Drawing tools shared by keepsakes, furniture, treats, toys and wall pieces |
| `src/detail.js` | Details for wall pieces, and all the oven treats |
| `src/furnish.js` | Details for furniture, garden and seasonal pieces, and the birthday cake |
| `src/playthings.js` | Toys, hats, garlands, the party table and the kitten basket |
| `src/petting.js` | Petting, purring and slow blinks |
| `src/quirks.js` | Quirks, and the small memories that dreams are made of |
| `src/trims.js` | The little details on furniture and decorations |
| `src/drift.js` | Falling petals, leaves and snow, and garlands |
| `src/toys.js` | The toys, and how cats play with them |
| `extras/meet-the-cats.html` | The original character sheet. The build also takes the basic cat shapes and shading from here |

Your cafe is saved in your browser. When the page runs as a Claude artifact, it also saves to your Claude account. This repository holds the game itself, not anybody's saved cafe.

### Tests

The tests open the game in a pretend phone and play it. Pictures go to `tests/out`.

```
npm install
npx playwright install chromium
npm test
```

To run a different one, use `node tests/run.js tests/toys.js`, or any other file in `tests/`.

## Credits

Imagined and directed by ndray904, and built with Claude.
