package com.example.gamelauncher

import android.os.Bundle
import android.view.ViewGroup
import android.webkit.WebView
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.consumeWindowInsets
import androidx.compose.ui.platform.ComposeView
import com.example.gamelauncher.ui.theme.GameLauncherTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // In debug builds, games can be inspected from desktop Chrome at chrome://inspect.
        WebView.setWebContentsDebuggingEnabled(BuildConfig.DEBUG)
        enableEdgeToEdge()
        setContent {
            GameLauncherTheme {
                AppNavHost()
            }
        }
        // Let window insets (status bar, camera cutout) reach the game's WebView, which
        // turns them into the page's env(safe-area-inset-*) values. Compose screens still
        // read the insets the normal way.
        (findViewById<ViewGroup>(android.R.id.content).getChildAt(0) as? ComposeView)
            ?.consumeWindowInsets = false
    }
}
