package com.cocido.polocuest.shared.domain.model

import kotlinx.serialization.Serializable

@Serializable
data class Quiz(
    val id: Long = 0,
    val sectorId: Long,
    val title: String,
    val timeLimitSeconds: Int,
    val isActive: Boolean = true,
    val questions: List<Question> = emptyList()
)