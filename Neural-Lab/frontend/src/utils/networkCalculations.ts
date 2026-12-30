import type { NetworkConfig } from '../types/network'

export interface NetworkMetrics {
  totalNeurons: number
  hiddenNeurons: number
  weights: number
  biases: number
  parameters: number
  connections: number
  operations: number
  activations: number
}

export function calculateNetworkMetrics(config: NetworkConfig): NetworkMetrics {
  const layers = config.layers.filter(
    element => element.kind === 'layer',
  )

  const totalNeurons = layers.reduce(
    (sum, layer) => sum + layer.neurons,
    0,
  )

  const hiddenNeurons = layers
    .filter(layer => layer.type === 'hidden')
    .reduce((sum, layer) => sum + layer.neurons, 0)

  const weights = layers.slice(0, -1).reduce(
    (sum, layer, index) =>
      sum + layer.neurons * layers[index + 1].neurons,
    0,
  )

  const biases = layers.slice(1).reduce(
    (sum, layer) => sum + layer.neurons,
    0,
  )

  const operations = config.layers.filter(
    element => element.kind === 'operation',
  ).length

  const activations = config.layers.filter(
    element => element.kind === 'activation',
  ).length

  return {
    totalNeurons,
    hiddenNeurons,
    weights,
    biases,
    parameters: weights + biases,
    connections: weights,
    operations,
    activations,
  }
}
