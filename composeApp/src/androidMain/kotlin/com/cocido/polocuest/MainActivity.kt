package com.cocido.polocuest

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.runtime.Composable
import org.koin.androidx.compose.KoinAndroidContext
import org.koin.core.annotation.KoinExperimentalAPI

class MainActivity : ComponentActivity() {
    @OptIn(KoinExperimentalAPI::class)
    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)

        val deepLinkSectorSlug = handleDeepLink(intent)

        setContent {
            KoinAndroidContext {
                AndroidApp(initialSectorSlug = deepLinkSectorSlug)
            }
        }
    }

    override fun onNewIntent(intent: Intent?) {
        super.onNewIntent(intent)
        intent?.let {
            val sectorSlug = handleDeepLink(it)
            // Handle new deep link while app is running
        }
    }

    private fun handleDeepLink(intent: Intent): String? {
        val data: Uri? = intent.data
        return when {
            data?.scheme == "polocuest" && data.host == "s" -> {
                data.pathSegments?.firstOrNull()
            }
            data?.scheme == "https" && data.host == "polocuest.app" -> {
                val path = data.pathSegments
                if (path?.size == 2 && path[0] == "s") {
                    path[1]
                } else null
            }
            else -> null
        }
    }
}

