package com.example.gamelauncher

import android.os.Bundle
import android.webkit.WebView
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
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
    }
}
