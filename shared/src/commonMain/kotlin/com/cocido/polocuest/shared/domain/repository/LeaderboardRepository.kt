package com.cocido.polocuest.shared.domain.repository

import com.cocido.polocuest.shared.domain.model.Leaderboard
import com.cocido.polocuest.shared.domain.model.LeaderboardScope

interface LeaderboardRepository {
    suspend fun getGlobalLeaderboard(): Result<Leaderboard>
    suspend fun getSectorLeaderboard(sectorId: Long): Result<Leaderboard>
}