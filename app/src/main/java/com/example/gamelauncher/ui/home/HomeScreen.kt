package com.example.gamelauncher.ui.home

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import coil.compose.SubcomposeAsyncImage
import com.example.gamelauncher.data.Game
import com.example.gamelauncher.ui.theme.GameLauncherTheme

@Composable
fun HomeScreen(
    onGameSelected: (Game) -> Unit,
    viewModel: HomeViewModel = viewModel(),
) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()
    HomeContent(state = state, onGameSelected = onGameSelected, onRetry = viewModel::refresh)
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun HomeContent(
    state: HomeUiState,
    onGameSelected: (Game) -> Unit,
    onRetry: () -> Unit,
) {
    Scaffold(
        topBar = { TopAppBar(title = { Text("Game Launcher") }) },
    ) { innerPadding ->
        Box(
            modifier = Modifier
                .fillMaxSize()
                .padding(innerPadding),
            contentAlignment = Alignment.Center,
        ) {
            when (state) {
                HomeUiState.Loading -> CircularProgressIndicator()
                is HomeUiState.Error -> Column(horizontalAlignment = Alignment.CenterHorizontally) {
                    Text(state.message, textAlign = TextAlign.Center)
                    Spacer(Modifier.height(16.dp))
                    Button(onClick = onRetry) { Text("Try again") }
                }
                is HomeUiState.Loaded -> if (state.games.isEmpty()) {
                    Text("No games yet")
                } else {
                    GameButtonList(games = state.games, onGameSelected = onGameSelected)
                }
            }
        }
    }
}

@Composable
private fun GameButtonList(games: List<Game>, onGameSelected: (Game) -> Unit) {
    LazyColumn(
        modifier = Modifier.fillMaxSize(),
        contentPadding = PaddingValues(16.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        items(games, key = { it.id }) { game ->
            val image = game.image?.takeIf { it.startsWith("https://") || it.startsWith("http://") }
            if (image != null) {
                CoverButton(game = game, imageUrl = image, onClick = { onGameSelected(game) })
            } else {
                TextButton(game = game, onClick = { onGameSelected(game) })
            }
        }
    }
}

/** The game's cover image is the button. Falls back to the title if the image can't load. */
@Composable
private fun CoverButton(game: Game, imageUrl: String, onClick: () -> Unit) {
    var failed by remember(imageUrl) { mutableStateOf(false) }
    if (failed) {
        TextButton(game = game, onClick = onClick)
        return
    }
    Card(
        onClick = onClick,
        modifier = Modifier
            .fillMaxWidth()
            .aspectRatio(16f / 9f),
        shape = RoundedCornerShape(20.dp),
        elevation = CardDefaults.cardElevation(defaultElevation = 4.dp, pressedElevation = 1.dp),
    ) {
        Box(Modifier.fillMaxSize()) {
            SubcomposeAsyncImage(
                model = imageUrl,
                contentDescription = game.title,
                contentScale = ContentScale.Crop,
                modifier = Modifier.fillMaxSize(),
                loading = {
                    Box(
                        Modifier
                            .fillMaxSize()
                            .background(MaterialTheme.colorScheme.surfaceVariant),
                        contentAlignment = Alignment.Center,
                    ) {
                        Text(game.title, style = MaterialTheme.typography.titleLarge)
                    }
                },
                onError = { failed = true },
            )
        }
    }
}

/** Plain button for a game with no cover image. */
@Composable
private fun TextButton(game: Game, onClick: () -> Unit) {
    Button(
        onClick = onClick,
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(horizontal = 20.dp, vertical = 16.dp),
    ) {
        Column(modifier = Modifier.fillMaxWidth()) {
            Text(game.title, style = MaterialTheme.typography.titleMedium)
            game.description?.let {
                Text(it, style = MaterialTheme.typography.bodySmall)
            }
        }
    }
}

@Preview(showBackground = true)
@Composable
private fun HomePreview() {
    GameLauncherTheme {
        HomeContent(
            state = HomeUiState.Loaded(
                listOf(
                    Game("a", "Sample Game", "https://example.com", "A short description"),
                    Game("b", "Another Game", "https://example.com"),
                )
            ),
            onGameSelected = {},
            onRetry = {},
        )
    }
}
