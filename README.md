# Game Launcher (prototype)

An Android app that shows a list of buttons, one per game, and opens the chosen
game's web page full screen in an in-app WebView. The list comes from a JSON file,
so new HTML games can be added without changing the app.

## Open and run it

1. In Android Studio, choose **File > Open** and pick this folder (the one with `settings.gradle.kts`).
2. Let Gradle sync. Android Studio downloads the Gradle wrapper, the Android plugin and the libraries.
   If it offers to upgrade the Android Gradle Plugin or libraries, that's safe to accept.
3. Pick a phone or emulator and press **Run**.

From a terminal with the Android SDK installed: `./gradlew assembleDebug`
(the APK lands in `app/build/outputs/apk/debug/`).

### Signed release build

The release APK is signed with a key made just for this app (it is not used for any app store). The keystore and its passwords are kept out of this repo. To sign, either put `keystore.properties` in the project root or set `FAMILYGAMES_KEYSTORE_PROPERTIES` to its path. The file holds:

```
storeFile=/path/to/familygames-release.jks
storePassword=...
keyAlias=familygames
keyPassword=...
```

Then run `./gradlew assembleRelease`. The APK lands in `app/build/outputs/apk/release/`. Keep the keystore safe: phones only accept an update that is signed with the same key.

## Change the game list

- **Live list:** edit `docs/games.json` and push. The app fetches it from
  `https://creativedrewy.github.io/FamilyGames/games.json` at launch (set in
  `REMOTE_CATALOG_URL` in `app/src/main/java/com/example/gamelauncher/data/CatalogConfig.kt`).
- **Bundled list:** `app/src/main/assets/games.json`, used when the app can't reach the site.

### JSON format

```json
{
  "version": 1,
  "games": [
    {
      "id": "2048",
      "title": "2048",
      "url": "https://play2048.co/",
      "description": "Optional line shown under the title",
      "image": "https://example.com/2048-cover.jpg"
    }
  ]
}
```

- `id`: unique, stable id for the game.
- `title`: text on the button.
- `url`: the page to open (`http` or `https`; other entries are skipped).
- `description`: optional subtitle, shown when there is no image.
- `image`: optional cover image, shown as the game's button (16:9 works best). If it's
  missing or can't load, the button shows the title and description instead.

Extra fields are ignored, so you can add things like `orientation` to the JSON
before the app uses them.

## How it behaves

- Home screen: a scrolling list of full-width buttons built from the JSON, with a loading
  spinner and a "Try again" button if the list can't be read.
- Game screen: full-screen WebView with JavaScript and localStorage (DOM storage) on, audio
  allowed to start without a tap, and the status and navigation bars hidden (swipe from an edge to show them).
- Links inside a game stay in the WebView. `mailto:`, `tel:` and similar links open in the matching app.
- Back goes back through the page's own history first, then returns to the list.
- Rotating the phone doesn't reload the game.
- In debug builds you can inspect a game from desktop Chrome at `chrome://inspect`.

## Stack

Kotlin 2.0.21, Jetpack Compose (BOM 2024.12.01, Material 3), Navigation Compose 2.8.5 with
type-safe routes, kotlinx.serialization 1.7.3, Android Gradle Plugin 8.7.3, Gradle 8.11.1.
minSdk 24 (Android 7.0), targetSdk and compileSdk 35. Package `com.example.gamelauncher`
(change `applicationId` and `namespace` in `app/build.gradle.kts` before publishing).

## Code map

- `MainActivity.kt`: sets up the theme and navigation.
- `AppNavHost.kt`: the two screens and their routes.
- `data/`: the JSON models, where the list comes from, and the loader.
- `ui/home/`: the button list and its ViewModel.
- `ui/game/GameScreen.kt`: the WebView screen.

## GitHub Pages

The `docs/` folder is the GitHub Pages site: a landing page that lists the games, and
`docs/games.json`, the same format the app reads. With Pages set to deploy from the `main`
branch's `/docs` folder, the list is served at
`https://creativedrewy.github.io/FamilyGames/games.json`, which is the address the app reads.

Each game lives in its own folder, `docs/games/<id>/index.html`, with its cover image
next to it as `docs/games/<id>/cover.jpg` (1280x720), and is served at
`https://creativedrewy.github.io/FamilyGames/games/<id>/`. To add a game, drop its HTML
file and cover in a new folder and add an entry to `docs/games.json` (and to
`app/src/main/assets/games.json`, the list the app falls back to when offline).

The covers were made from headless-browser screenshots of each game; the scripts are in
`tools/covers/`.
