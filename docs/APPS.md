# Installing the game, and editing its maps

## In the browser, installed
The server sends a web app manifest and a service worker, so browsers that support it offer to install the game. About twenty seconds after the first visit a copy of every file is stored on the device. From then on **Play alone** works without a network or a server: the whole world runs in the page, and those characters are saved on that device. Online play still needs the server.

Service workers need `https`, or `localhost`.

## As a phone app (Capacitor)
`capacitor.config.json` is ready and points at the solo build:

```sh
npm run solo                                   # writes dist/
npm install --no-save @capacitor/core @capacitor/cli @capacitor/android   # or @capacitor/ios
npx cap add android                            # makes the android/ project
npx cap sync && npx cap open android           # opens it in Android Studio
```

Building the app itself needs Android Studio, or a Mac with Xcode for iOS. The app holds the solo game. The step `cap add android` has been run against this project; an installed app has not been tested on a phone.

## Editing maps in Tiled
[Tiled](https://www.mapeditor.org) can open every map in the game.

```sh
npm run tiled out haven      # writes tools/tiled/haven.tmj (leave the name out for all maps)
                             # open it in Tiled, paint ground, move, add or delete things, save
npm run tiled in haven       # compares it with the generated map and writes shared/edits.js
```

Only the differences are kept, in `shared/edits.js`. Server and client both read it, so restart the server and reload the page afterwards. The layer with people and gates is only there to look at. A map has to keep its size, and the layer format has to stay CSV.

`python3 art/tiled.py` redraws the ground tiles for Tiled after a change to the terrain art.
