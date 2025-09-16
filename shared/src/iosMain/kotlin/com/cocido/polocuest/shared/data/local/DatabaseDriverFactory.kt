package com.cocido.polocuest.shared.data.local

import app.cash.sqldelight.db.SqlDriver
import app.cash.sqldelight.driver.native.NativeSqliteDriver
import com.cocido.polocuest.shared.database.PoloCuestDatabase

actual class DatabaseDriverFactory {
    actual fun createDriver(): SqlDriver {
        return NativeSqliteDriver(
            PoloCuestDatabase.Schema,
            "polocuest.db"
        )
    }
}