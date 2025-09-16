package com.cocido.polocuest.shared.domain.repository

import com.cocido.polocuest.shared.domain.model.User

interface AuthRepository {
    suspend fun loginWithGoogle(idToken: String): Result<User>
    suspend fun getCurrentUser(): User?
    suspend fun logout()
    suspend fun isLoggedIn(): Boolean
    suspend fun getAccessToken(): String?
    suspend fun refreshToken(): Result<Unit>
}