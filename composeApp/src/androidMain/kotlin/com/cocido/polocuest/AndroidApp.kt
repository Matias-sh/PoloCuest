package com.cocido.polocuest

import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Surface
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import com.cocido.polocuest.presentation.screens.LoginScreen
import com.cocido.polocuest.presentation.screens.HomeScreen
import com.cocido.polocuest.presentation.screens.QuizScreen
import com.cocido.polocuest.presentation.screens.LeaderboardScreen
import com.cocido.polocuest.presentation.screens.ProfileScreen
import com.cocido.polocuest.presentation.screens.QRScannerScreen
import com.cocido.polocuest.presentation.theme.PoloCuestTheme

@Composable
fun AndroidApp(initialSectorSlug: String? = null) {
    PoloCuestTheme {
        Surface(
            modifier = Modifier.fillMaxSize(),
            color = MaterialTheme.colorScheme.background
        ) {
            val navController = rememberNavController()

            LaunchedEffect(initialSectorSlug) {
                initialSectorSlug?.let { slug ->
                    navController.navigate("quiz/$slug")
                }
            }

            NavHost(
                navController = navController,
                startDestination = "login"
            ) {
                composable("login") {
                    LoginScreen(
                        onLoginSuccess = {
                            navController.navigate("home") {
                                popUpTo("login") { inclusive = true }
                            }
                        }
                    )
                }

                composable("home") {
                    HomeScreen(
                        onNavigateToQRScanner = {
                            navController.navigate("qr_scanner")
                        },
                        onNavigateToProfile = {
                            navController.navigate("profile")
                        },
                        onNavigateToLeaderboard = {
                            navController.navigate("leaderboard")
                        }
                    )
                }

                composable("quiz/{sectorSlug}") { backStackEntry ->
                    val sectorSlug = backStackEntry.arguments?.getString("sectorSlug") ?: ""
                    QuizScreen(
                        quizId = sectorSlug,
                        onNavigateBack = { navController.popBackStack() }
                    )
                }

                composable("qr_scanner") {
                    QRScannerScreen(
                        onNavigateBack = { navController.popBackStack() },
                        onQRCodeDetected = { sectorSlug ->
                            navController.navigate("quiz/$sectorSlug") {
                                popUpTo("qr_scanner") { inclusive = true }
                            }
                        }
                    )
                }

                composable("leaderboard") {
                    LeaderboardScreen(
                        onNavigateBack = { navController.popBackStack() }
                    )
                }

                composable("profile") {
                    ProfileScreen(
                        onNavigateBack = { navController.popBackStack() }
                    )
                }
            }
        }
    }
}