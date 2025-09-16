package com.cocido.polocuest.shared.di

import android.content.Context
import com.cocido.polocuest.shared.data.local.DatabaseDriverFactory
import org.koin.dsl.module

actual val platformModule = module {
    single<DatabaseDriverFactory> { DatabaseDriverFactory(get<Context>()) }
}