package com.cocido.polocuest

interface Platform {
    val name: String
}

expect fun getPlatform(): Platform