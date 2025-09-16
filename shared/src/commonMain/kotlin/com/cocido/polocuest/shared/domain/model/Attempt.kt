package com.cocido.polocuest.shared.domain.model

import kotlinx.serialization.Serializable

@Serializable
data class Attempt(
    val id: Long = 0,
    val userId: Long,
    val quizId: Long,
    val sectorId: Long,
    val startedAt: Long,
    val finishedAt: Long? = null,
    val elapsedSeconds: Int? = null,
    val score: Int? = null,
    val answersJson: String? = null,
    val synced: Boolean = false
)