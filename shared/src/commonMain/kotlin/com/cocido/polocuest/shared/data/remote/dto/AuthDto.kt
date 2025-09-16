package com.cocido.polocuest.shared.data.remote.dto

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

@Serializable
data class GoogleAuthRequest(
    @SerialName("id_token") val idToken: String
)

@Serializable
data class AuthResponse(
    @SerialName("access_token") val accessToken: String,
    @SerialName("refresh_token") val refreshToken: String,
    val user: UserDto
)

@Serializable
data class UserDto(
    val id: Long,
    @SerialName("google_sub") val googleSub: String,
    @SerialName("display_name") val displayName: String?,
    val email: String,
    @SerialName("photo_url") val photoUrl: String?,
    @SerialName("total_points") val totalPoints: Int
)