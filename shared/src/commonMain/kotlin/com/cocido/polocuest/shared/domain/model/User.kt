package com.cocido.polocuest.shared.domain.model

import kotlinx.serialization.Serializable

@Serializable
data class User(
    val id: Long = 0,
    val googleSub: String,
    val displayName: String?,
    val email: String,
    val photoUrl: String?,
    val totalPoints: Int = 0,
    val createdAt: Long,
    val updatedAt: Long
)