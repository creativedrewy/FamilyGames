package com.example.gamelauncher.data

import kotlinx.serialization.Serializable

/**
 * The shape of games.json. The remote JSON published by the games
 * repository should use exactly this format.
 *
 * Unknown keys are ignored, so new fields (thumbnails, orientation, tags...)
 * can be added to the JSON before the app knows about them.
 */
@Serializable
data class GameCatalog(
    val version: Int = 1,
    val games: List<Game> = emptyList(),
)

@Serializable
data class Game(
    /** Stable unique id, e.g. "flick-pipe". */
    val id: String,
    /** Text shown on the button. */
    val title: String,
    /** Page loaded in the web view when the button is tapped. */
    val url: String,
    /** Optional one-line subtitle shown under the title. */
    val description: String? = null,
)
