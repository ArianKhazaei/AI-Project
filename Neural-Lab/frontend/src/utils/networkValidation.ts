import type { NetworkConfig } from '../types/network'

type ShapeResult = {
  shape: number[]
  errors: string[]
}

function product(shape: number[]): number {
  return shape.reduce((total, dimension) => total * dimension, 1)
}

function inferReshape(
  currentShape: number[],
  dimensions: number[],
): ShapeResult {
  const errors: string[] = []
  const inferredCount = dimensions.filter(value => value === -1).length

  if (
    dimensions.length === 0 ||
    dimensions.some(value => !Number.isInteger(value) || value === 0 || value < -1) ||
    inferredCount > 1
  ) {
    return { shape: currentShape, errors: ['ابعاد Reshape نامعتبر است.'] }
  }

  const currentSize = product(currentShape)
  const knownSize = product(dimensions.filter(value => value !== -1))

  if (inferredCount === 1) {
    if (knownSize <= 0 || currentSize % knownSize !== 0) {
      return {
        shape: currentShape,
        errors: ['ابعاد Reshape با تعداد عناصر ورودی سازگار نیست.'],
      }
    }

    const inferredDimension = currentSize / knownSize

    if (inferredDimension < 1) {
      return {
        shape: currentShape,
        errors: ['بُعد استنتاج‌شده در Reshape نامعتبر است.'],
      }
    }

    return {
      shape: dimensions.map(value => value === -1 ? inferredDimension : value),
      errors,
    }
  }

  if (knownSize !== currentSize) {
    return {
      shape: currentShape,
      errors: ['تعداد عناصر قبل و بعد از Reshape باید برابر باشد.'],
    }
  }

  return { shape: [...dimensions], errors }
}

function validateShape(config: NetworkConfig): string[] {
  const errors: string[] = []
  const elements = config.layers
  const input = elements.find(
    element => element.kind === 'layer' && element.type === 'input',
  )

  if (!input || input.kind !== 'layer') return errors

  let shape = [input.neurons]

  for (let index = 1; index < elements.length; index++) {
    const element = elements[index]
    const position = index + 1

    if (element.kind === 'layer') {
      if (element.type === 'output') {
        if (shape.length !== 1) {
          errors.push(
            `Shape خروجی نامعتبر است: Output باید ورودی دوبعدی شامل Batch و Features دریافت کند (گره ${position}).`,
          )
        } else if (shape[0] !== element.neurons) {
          errors.push(
            `ابعاد خروجی شبکه (${shape[0]}) با تعداد نورون‌های Output (${element.neurons}) برابر نیست.`,
          )
        }
      } else if (element.type === 'hidden') {
        if (shape.length < 1 || shape.some(value => value < 1)) {
          errors.push(`Shape ورودی Dense در گره ${position} نامعتبر است.`)
        } else {
          shape = [...shape.slice(0, -1), element.neurons]
        }
      }

      continue
    }

    if (element.kind === 'activation') continue

    const dimensions = element.dimensions ?? []

    if (element.operation === 'flatten') {
      shape = [product(shape)]
      continue
    }

    if (element.operation === 'reshape') {
      const result = inferReshape(shape, dimensions)
      errors.push(...result.errors.map(error => `${error} (گره ${position})`))
      if (result.errors.length === 0) shape = result.shape
      continue
    }

    if (element.operation === 'permute') {
      const validPermutation =
        dimensions.length === shape.length &&
        dimensions.every(
          value => Number.isInteger(value) && value >= 0 && value < shape.length,
        ) &&
        new Set(dimensions).size === shape.length

      if (!validPermutation) {
        errors.push(
          `Permute در گره ${position} باید جایگشت کاملی از ابعاد فعلی [${shape.join(', ')}] باشد.`,
        )
      } else {
        shape = dimensions.map(dimension => shape[dimension])
      }
    }
  }

  return errors
}

export function validateNetwork(config: NetworkConfig): string[] {
  const errors: string[] = []
  const elements = config.layers
  const layers = elements.filter(element => element.kind === 'layer')

  if (config.architecture !== 'MLP') {
    errors.push('در حال حاضر فقط معماری MLP پشتیبانی می‌شود.')
  }

  if (layers.length < 2) {
    errors.push('شبکه باید حداقل یک Input و یک Output داشته باشد.')
    return errors
  }

  if (layers[0].type !== 'input') {
    errors.push('اولین لایه شبکه باید Input باشد.')
  }

  if (layers[layers.length - 1].type !== 'output') {
    errors.push('آخرین لایه شبکه باید Output باشد.')
  }

  if (layers.filter(layer => layer.type === 'input').length !== 1) {
    errors.push('شبکه باید دقیقاً یک Input داشته باشد.')
  }

  if (layers.filter(layer => layer.type === 'output').length !== 1) {
    errors.push('شبکه باید دقیقاً یک Output داشته باشد.')
  }

  if (elements[0]?.kind !== 'layer' || elements[0].type !== 'input') {
    errors.push('هیچ گره‌ای نباید قبل از Input قرار بگیرد.')
  }

  const lastElement = elements[elements.length - 1]

  if (!lastElement || lastElement.kind !== 'layer' || lastElement.type !== 'output') {
    errors.push('Output باید آخرین گره شبکه باشد.')
  }

  const ids = elements.map(element => element.id)

  if (ids.some(id => !id.trim())) {
    errors.push('شناسه گره‌ها نمی‌تواند خالی باشد.')
  }

  if (new Set(ids).size !== ids.length) {
    errors.push('شناسه گره‌ها باید یکتا باشند.')
  }

  elements.forEach((element, index) => {
    if (element.kind === 'layer') {
      if (
        !Number.isInteger(element.neurons) ||
        element.neurons < 1 ||
        element.neurons > 4096
      ) {
        errors.push(`تعداد نورون‌های گره ${index + 1} نامعتبر است.`)
      }

      if (element.type === 'input' && index !== 0) {
        errors.push('Input باید اولین گره باشد.')
      }

      if (element.type === 'output' && index !== elements.length - 1) {
        errors.push('Output باید آخرین گره باشد.')
      }
    }

    if (element.kind === 'operation') {
      const dimensions = element.dimensions ?? []

      if (element.operation === 'permute') {
        if (
          dimensions.length < 1 ||
          dimensions.some(value => !Number.isInteger(value) || value < 0) ||
          new Set(dimensions).size !== dimensions.length
        ) {
          errors.push(`ابعاد Permute در گره ${index + 1} نامعتبر است.`)
        }
      }

      if (element.operation === 'reshape') {
        const inferredDimensions = dimensions.filter(value => value === -1).length

        if (
          dimensions.length < 1 ||
          dimensions.some(
            value => !Number.isInteger(value) || value === 0 || value < -1,
          ) ||
          inferredDimensions > 1
        ) {
          errors.push(`ابعاد Reshape در گره ${index + 1} نامعتبر است.`)
        }
      }
    }
  })

  if (
    layers.length >= 2 &&
    elements[0]?.kind === 'layer' &&
    elements[0].type === 'input' &&
    lastElement?.kind === 'layer' &&
    lastElement.type === 'output'
  ) {
    errors.push(...validateShape(config))
  }

  return [...new Set(errors)]
}
