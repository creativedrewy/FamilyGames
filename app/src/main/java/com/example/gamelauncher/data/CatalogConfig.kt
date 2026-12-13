package com.example.gamelauncher.data

/**
 * Where the game list comes from.
 *
 * The app fetches the game list from the FamilyGames GitHub Pages site
 * (docs/games.json in the repo) on launch, and falls back to the bundled
 * file app/src/main/assets/games.json if the network request fails.
 */
object CatalogConfig {
    /** Remote catalog URL, or null to use only the bundled asset. */
    val REMOTE_CATALOG_URL: String? = "https://creativedrewy.github.io/FamilyGames/games.json"

    /** File name of the bundled catalog inside app/src/main/assets/. */
    const val BUNDLED_CATALOG_ASSET = "games.json"

    const val NETWORK_TIMEOUT_MS = 10_000
}
