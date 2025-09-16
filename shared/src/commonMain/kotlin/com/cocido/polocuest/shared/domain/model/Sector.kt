package com.cocido.polocuest.shared.domain.model

import kotlinx.serialization.Serializable

@Serializable
data class Sector(
    val id: Long = 0,
    val name: String,
    val description: String?,
    val slug: String,
    val orderIndex: Int?,
    val imageUrl: String?,
    val isActive: Boolean = true
) {
    val isCompleted: Boolean = false
    val bestScore: Int? = null
}