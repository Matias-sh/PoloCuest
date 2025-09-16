package com.cocido.polocuest.shared.data.remote.dto

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

@Serializable
data class LeaderboardResponse(
    val scope: String,
    @SerialName("sector_id") val sectorId: Long? = null,
    val entries: List<LeaderboardEntryDto>
)

@Serializable
data class LeaderboardEntryDto(
    val rank: Int,
    val user: UserDto,
    val score: Int,
    @SerialName("sectors_completed") val sectorsCompleted: Int? = null
)