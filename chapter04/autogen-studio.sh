#!/bin/bash

api_key=`grep 'OPENAI_API_KEY' .env | awk -F "[=']" '{print $3}'`
base_url=`grep 'OPENAI_API_BASE_URL' .env | awk -F "[=']" '{print $3}'`

if [[ -z "$api_key" || -z "$base_url" ]]; then
  echo "没在 .env 文件找到合法的 OPENAI_API_KEY 和 OPENAI_API_BASE_URL 配置"
  exit 1
fi

# AutoGen Studio 底层使用 openai-python 包，支持以下环境变量设置模型平台的 API Key 和 Base URL
export OPENAI_API_KEY=$api_key
export OPENAI_BASE_URL=$base_url

uv run autogenstudio ui --host 0.0.0.0 --port 8081