package com.cocido.polocuest.shared.di

import com.cocido.polocuest.shared.data.local.DatabaseDriverFactory
import com.cocido.polocuest.shared.data.remote.api.PoloCuestApi
import com.cocido.polocuest.shared.database.PoloCuestDatabase
import com.cocido.polocuest.shared.domain.usecase.CalculateScoreUseCase
import io.ktor.client.*
import io.ktor.client.plugins.*
import io.ktor.client.plugins.auth.*
import io.ktor.client.plugins.auth.providers.*
import io.ktor.client.plugins.contentnegotiation.*
import io.ktor.client.plugins.logging.*
import io.ktor.serialization.kotlinx.json.*
import kotlinx.serialization.json.Json
import org.koin.core.context.startKoin
import org.koin.core.module.Module
import org.koin.dsl.module

expect val platformModule: Module

val sharedModule = module {

    single {
        Json {
            ignoreUnknownKeys = true
            isLenient = true
            encodeDefaults = false
        }
    }

    single {
        HttpClient {
            install(ContentNegotiation) {
                json(get())
            }
            install(Logging) {
                logger = Logger.DEFAULT
                level = LogLevel.INFO
            }
            install(Auth) {
                bearer {
                    loadTokens {
                        // Will be implemented in platform-specific code
                        null
                    }
                    refreshTokens {
                        // Will be implemented in platform-specific code
                        null
                    }
                }
            }
            defaultRequest {
                url("http://localhost:8000/api/")
            }
        }
    }

    single { PoloCuestApi(get()) }

    single<DatabaseDriverFactory> { get() }

    single {
        PoloCuestDatabase(get<DatabaseDriverFactory>().createDriver())
    }

    single { CalculateScoreUseCase() }
}

fun initKoin(appDeclaration: org.koin.core.KoinApplication.() -> Unit = {}) {
    startKoin {
        appDeclaration()
        modules(sharedModule + platformModule)
    }
}