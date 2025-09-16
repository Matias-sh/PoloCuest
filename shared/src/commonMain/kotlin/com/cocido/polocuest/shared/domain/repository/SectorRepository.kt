package com.cocido.polocuest.shared.domain.repository

import com.cocido.polocuest.shared.domain.model.Sector
import kotlinx.coroutines.flow.Flow

interface SectorRepository {
    suspend fun getSectors(): Result<List<Sector>>
    fun getSectorsFlow(): Flow<List<Sector>>
    suspend fun getSectorBySlug(slug: String): Sector?
    suspend fun syncSectors(): Result<Unit>
}