package com.cocido.polocuest

import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import com.cocido.polocuest.presentation.theme.PoloCuestTheme
import com.cocido.polocuest.presentation.screens.LoginScreen

@Composable
fun App(initialSectorSlug: String? = null) {
    PoloCuestTheme {
        Surface(
            modifier = Modifier.fillMaxSize(),
            color = MaterialTheme.colorScheme.background
        ) {
            // Simple placeholder for commonMain
            LoginScreen(
                onLoginSuccess = {
                    // TODO: Navigate to home
                }
            )
        }
    }
}