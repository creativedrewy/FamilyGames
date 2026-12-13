package com.example.gamelauncher.data

import android.content.Context
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.serialization.json.Json
import java.net.HttpURLConnection
import java.net.URL

/**
 * Loads the list of games: the remote JSON when [CatalogConfig.REMOTE_CATALOG_URL]
 * is set and reachable, otherwise the bundled assets/games.json.
 */
class GameCatalogRepository(private val context: Context) {

    private val json = Json {
        ignoreUnknownKeys = true
        isLenient = true
    }

    suspend fun loadGames(): List<Game> = withContext(Dispatchers.IO) {
        val remoteUrl = CatalogConfig.REMOTE_CATALOG_URL
        val catalog = if (remoteUrl != null) {
            runCatching { parse(fetch(remoteUrl)) }
                .getOrElse { loadBundled() }
        } else {
            loadBundled()
        }
        catalog.games.filter { it.url.startsWith("http://") || it.url.startsWith("https://") }
    }

    fun parse(text: String): GameCatalog = json.decodeFromString(GameCatalog.serializer(), text)

    private fun loadBundled(): GameCatalog =
        context.assets.open(CatalogConfig.BUNDLED_CATALOG_ASSET)
            .bufferedReader()
            .use { parse(it.readText()) }

    private fun fetch(url: String): String {
        val connection = URL(url).openConnection() as HttpURLConnection
        return try {
            connection.connectTimeout = CatalogConfig.NETWORK_TIMEOUT_MS
            connection.readTimeout = CatalogConfig.NETWORK_TIMEOUT_MS
            connection.setRequestProperty("Accept", "application/json")
            val code = connection.responseCode
            check(code in 200..299) { "Catalog request failed with HTTP $code" }
            connection.inputStream.bufferedReader().use { it.readText() }
        } finally {
            connection.disconnect()
        }
    }
}
