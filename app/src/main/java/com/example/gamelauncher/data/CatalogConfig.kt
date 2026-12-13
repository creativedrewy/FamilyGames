package com.example.gamelauncher.data

/**
 * Where the game list comes from.
 *
 * Right now the app reads the bundled file app/src/main/assets/games.json.
 * When the games repository publishes its JSON, put the raw URL here
 * (for example a GitHub "raw" link) and the app will fetch it on launch,
 * falling back to the bundled file if the network request fails.
 */
object CatalogConfig {
    /** Remote catalog URL, or null to use only the bundled asset. */
    val REMOTE_CATALOG_URL: String? = null

    /** File name of the bundled catalog inside app/src/main/assets/. */
    const val BUNDLED_CATALOG_ASSET = "games.json"

    const val NETWORK_TIMEOUT_MS = 10_000
}
