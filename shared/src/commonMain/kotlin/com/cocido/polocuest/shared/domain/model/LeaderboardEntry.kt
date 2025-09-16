package com.cocido.polocuest.shared.domain.model

import kotlinx.serialization.Serializable

@Serializable
data class LeaderboardEntry(
    val rank: Int,
    val user: User,
    val score: Int,
    val sectorsCompleted: Int? = null
)

@Serializable
data class Leaderboard(
    val scope: LeaderboardScope,
    val sectorId: Long? = null,
    val entries: List<LeaderboardEntry>
)

@Serializable
enum class LeaderboardScope {
    GLOBAL,
    SECTOR
}