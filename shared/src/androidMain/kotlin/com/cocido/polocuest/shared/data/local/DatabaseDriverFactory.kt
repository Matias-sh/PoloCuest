package com.cocido.polocuest.shared.data.local

import android.content.Context
import app.cash.sqldelight.db.SqlDriver
import app.cash.sqldelight.driver.android.AndroidSqliteDriver
import com.cocido.polocuest.shared.database.PoloCuestDatabase

actual class DatabaseDriverFactory(private val context: Context) {
    actual fun createDriver(): SqlDriver {
        return AndroidSqliteDriver(
            PoloCuestDatabase.Schema,
            context,
            "polocuest.db"
        )
    }
}