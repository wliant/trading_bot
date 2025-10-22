FROM node:20-alpine as base

WORKDIR /app

# Install dependencies based on package.json and package-lock.json
COPY package*.json ./
RUN npm ci

# Development stage
FROM base as development

# Copy application code
COPY . .

# Expose port
EXPOSE 3000

# Start development server
CMD ["npm", "run", "dev"]
