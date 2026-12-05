---
source_url: https://docs.expo.dev/develop/app-navigation
source_hash: sha256:be5cf9e065f5d3ac5d47382608e45998e11f242be5a8618867a7cab3822b21ba
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo 与 React Native 应用中的导航

了解在 Expo 与 React Native 项目中集成导航的推荐做法。

React Native 核心库不包含内置的导航方案，因此你可以选择最适合自己需求的导航库。对于 Expo 和 React Native 应用，一般是在 [React Navigation](https://reactnavigation.org/) 与 [Expo Router](../router/introduction.md)之间二选一。

## 为什么 React Native 应用需要导航库

React Native 核心包含基础的 UI 组件、触摸处理、设备 API 和网络能力，但不包含存储、相机、地图、大多数设备传感器，以及**导航**！这些被期望由社区库来提供。

## React Navigation

React Navigation 是一个基于组件的导航库，在 React Native 生态中被广泛使用。它让你可以完全用代码组合 stack、tab 和 drawer 导航器，从而实现复杂流程、自定义转场和应用特有的 UX 模式。

该库带来各平台原生的外观与体验、流畅的动画与手势、移动端与 Web 统一的路由、自动深度链接、静态配置下的类型化路由，并具有极高的可定制性。

[React Navigation：入门](https://reactnavigation.org/docs/getting-started) — 了解如何开始使用 React Navigation。

## Expo Router（Expo 项目推荐）

Expo Router 是面向 Expo 与 React Native 项目的基于文件的路由库。遵循 **app** 目录约定，它把文件变成路由，并与 Expo 深度集成，无需额外配置即可配合 [Expo CLI](https://docs.expo.dev/more/expo-cli.md) 和打包流程使用。该库还提供了类型化路由、动态路由、开发环境的懒加载打包、Web 静态渲染以及自动深度链接等特性。

用 `npx create-expo-app@latest` 创建的新 Expo 项目默认包含 Expo Router。

[Expo Router 简介](../router/introduction.md) — Expo Router 是一个开源路由库，用于构建用 Expo 打造的通用 React Native 应用。

[安装](../router/installation.md) — 了解如何通过创建使用 Expo Router 的新项目、或把该库加入现有项目来快速开始。

[核心概念](../router/basics/core-concepts.md) — 了解 Expo 中基于文件的路由的核心概念。
