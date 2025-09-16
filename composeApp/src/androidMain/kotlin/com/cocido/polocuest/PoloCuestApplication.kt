package com.cocido.polocuest

import android.app.Application
import com.cocido.polocuest.shared.di.initKoin
import org.koin.android.ext.koin.androidContext

class PoloCuestApplication : Application() {
    override fun onCreate() {
        super.onCreate()

        initKoin {
            androidContext(this@PoloCuestApplication)
        }
    }
}