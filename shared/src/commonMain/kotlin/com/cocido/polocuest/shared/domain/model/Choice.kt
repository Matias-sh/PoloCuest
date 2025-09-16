package com.cocido.polocuest.shared.domain.model

import kotlinx.serialization.Serializable

@Serializable
data class Choice(
    val id: Long = 0,
    val questionId: Long,
    val text: String,
    val isCorrect: Boolean,
    val orderIndex: Int,
    val isSelected: Boolean = false
)