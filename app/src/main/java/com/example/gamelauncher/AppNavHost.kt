package com.example.gamelauncher

import androidx.compose.runtime.Composable
import androidx.lifecycle.Lifecycle
import androidx.navigation.NavHostController
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import androidx.navigation.toRoute
import com.example.gamelauncher.ui.game.GameScreen
import com.example.gamelauncher.ui.home.HomeScreen
import kotlinx.serialization.Serializable

@Serializable
object HomeRoute

@Serializable
data class GameRoute(val id: String, val url: String)

@Composable
fun AppNavHost(navController: NavHostController = rememberNavController()) {
    NavHost(navController = navController, startDestination = HomeRoute) {
        composable<HomeRoute> {
            HomeScreen(
                onGameSelected = { game ->
                    // Ignore extra taps while the screen is already changing.
                    val current = navController.currentBackStackEntry?.lifecycle?.currentState
                    if (current == Lifecycle.State.RESUMED) {
                        navController.navigate(GameRoute(id = game.id, url = game.url))
                    }
                },
            )
        }
        composable<GameRoute> { entry ->
            val route = entry.toRoute<GameRoute>()
            GameScreen(url = route.url)
        }
    }
}
