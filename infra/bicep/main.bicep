param location string = resourceGroup().location
param storageAccountName string
param databricksWorkspaceName string
param synapseWorkspaceName string
param keyVaultName string

module storage './storage_account.bicep' = {
  name: 'storageModule'
  params: {
    location: location
    storageAccountName: storageAccountName
  }
}

module databricks './databricks_workspace.bicep' = {
  name: 'databricksModule'
  params: {
    location: location
    databricksWorkspaceName: databricksWorkspaceName
  }
}

module synapse './synapse_workspace.bicep' = {
  name: 'synapseModule'
  params: {
    location: location
    synapseWorkspaceName: synapseWorkspaceName
  }
}

module keyvault './key_vault.bicep' = {
  name: 'keyVaultModule'
  params: {
    location: location
    keyVaultName: keyVaultName
  }
}
