param location string
param synapseWorkspaceName string

resource syn 'Microsoft.Synapse/workspaces@2021-06-01' = {
  name: synapseWorkspaceName
  location: location
  properties: {
    sqlAdministratorLogin: 'sqladminuser'
    sqlAdministratorLoginPassword: 'ReplaceWithSecret'
    managedResourceGroupName: '${synapseWorkspaceName}-managed-rg'
    publicNetworkAccess: 'Enabled'
  }
}
