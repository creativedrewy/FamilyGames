package com.example.gamelauncher.data

import kotlinx.serialization.Serializable

/**
 * The shape of games.json. The remote JSON published by the games
 * repository should use exactly this format.
 *
 * Unknown keys are ignored, so new fields (orientation, tags...)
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
    /** Optional one-line subtitle, used when there is no cover image. */
    val description: String? = null,
    /** Optional cover image (16:9 works best) shown as the game's button. */
    val image: String? = null,
)
